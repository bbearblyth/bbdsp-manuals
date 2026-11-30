// Renders PiPELiNE's opening picture for the manual site: three columns of
// cards with a split and two merges, every card on and playing a held chord.
// Built against a clean `git archive HEAD` copy of PiPELiNE (see README).
// Run: PipelineShowcase <out.png>
#include <JuceHeader.h>
#include "PluginProcessor.h"
#include "PluginEditor.h"
#include <iostream>

namespace
{
    constexpr double sr = 48000.0;
    constexpr int block = 512;

    struct Head : juce::AudioPlayHead
    {
        double ppq = 0.0;
        juce::Optional<PositionInfo> getPosition() const override
        {
            PositionInfo info;
            info.setBpm (120.0);
            info.setPpqPosition (ppq);
            info.setIsPlaying (true);
            info.setTimeSignature (juce::AudioPlayHead::TimeSignature { 4, 4 });
            return info;
        }
    };
}

int main (int argc, char* argv[])
{
    juce::ScopedJuceInitialiser_GUI init;
    MIDIConfusionAudioProcessor proc;
    Head head;
    proc.setRateAndBufferSizeDetails (sr, block);
    proc.prepareToPlay (sr, block);
    proc.setPlayHead (&head);

    auto set = [&] (const juce::String& id, float v)
    {
        if (auto* p = proc.apvts.getParameter (id)) p->setValueNotifyingHost (p->convertTo0to1 (v));
        else std::cout << "no parameter " << id << std::endl;
    };

    auto& chain = proc.moduleChain;
    // Column 1: a chord, strummed, then harmonised.  Column 2: a random-walk melody that the
    // chord also feeds sideways (a merge) into the arpeggiator.  Column 3: a rhythm.
    const char* grid[4][3] = { { "chordTrigger", "brownian", "euclid" },
                               { "strummer",     "arpeggiator", "noteRepeater" },
                               { "harmonizer",   "glitch",      "glide" },
                               { "quantizer",    "velocityGate", "lfo" } };
    for (int row = 0; row < 4; ++row)
        for (int col = 0; col < 3; ++col)
        {
            chain.placeAt (grid[row][col], col, row);   // same-column neighbours wire themselves
            set (juce::String (grid[row][col]) + "_enabled", 1.0f);
        }
    chain.connect ("chordTrigger", "arpeggiator", true, true);   // split: the chord goes down AND sideways
    chain.connect ("glitch", "glide", true, true);               // merge: glide hears the repeater and the glitch

    // Hold a chord for a couple of bars so every card's animation is lit.
    for (int b = 0; b < (int) (3.0 * sr / block); ++b)
    {
        juce::AudioBuffer<float> audio (2, block);
        juce::MidiBuffer midi;
        if (b == 0)
            for (int n : { 48, 60, 64, 67 })
                midi.addEvent (juce::MidiMessage::noteOn (1, n, (juce::uint8) 100), 0);
        proc.processBlock (audio, midi);
        head.ppq += 2.0 * block / sr;
    }

    std::unique_ptr<juce::AudioProcessorEditor> ed (proc.createEditor());
    if (auto* e = dynamic_cast<MIDIConfusionAudioProcessorEditor*> (ed.get())) e->setModShown (false);
    ed->setSize (1500, 1010);
    juce::MessageManager::getInstance()->runDispatchLoopUntil (600);

    auto image = ed->createComponentSnapshot (ed->getLocalBounds(), true, 1.0f);
    juce::File out (juce::File::getCurrentWorkingDirectory().getChildFile (argc > 1 ? argv[1] : "pipeline_showcase.png"));
    out.deleteFile();
    juce::FileOutputStream stream (out);
    juce::PNGImageFormat().writeImageToStream (image, stream);
    std::cout << "wrote " << out.getFullPathName() << std::endl;
    return image.isValid() ? 0 : 1;
}
