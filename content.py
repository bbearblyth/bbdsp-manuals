# The words of the manual. build.py turns this into the pages in docs/.
#
# Each control row is (NAME, range, default, what it does).
# Names are written as they appear on the plugin's panel.

KINDS = {
    "fx":    "AUDIO FX",
    "inst":  "INSTRUMENT",
    "midi":  "MIDI FX",
    "mfx":   "MIDI-CONTROLLED FX",
}

PLUGINS = [
# ---------------------------------------------------------------------------
dict(
    slug="pipeline", name="PiPELiNE", accent="#F6AE28", kind="midi", motion="pipe",
    what="MIDI EFFECTS CHAIN",
    tagline="Arpeggiator, strummer, harmoniser, chord trigger, melody generators and CC LFOs as cards you chain in any order.",
    intro=[
        "PiPELiNE is a chain of MIDI tools. Each tool is a card: an arpeggiator, a strummer, a harmoniser, "
        "an LFO that draws CC curves, a melody generator, and more. Notes come in through three INPUTs, "
        "flow down through the cards you wire up (in one chain, or split and merged across several), and leave for your instrument.",
        "Because the order matters, the same cards can do very different jobs. A harmoniser before an "
        "arpeggiator arpeggiates the harmony; after it, every arpeggiated note gets its own harmony.",
    ],
    images=[("pipeline_showcase.webp", "Twelve cards on three inputs. The chord splits: down into the Strummer and across into the Arpeggiator. Lower down, the Glitch feeds sideways into the Glide, which also hears the Note Repeater above it."),
            ("pipeline_pads_complexity.webp", "PADS FROM and PRESET along the top; the Melodifier opened with COMPLEXITY thinning its phrase (thinned notes are outlines), and a Note Repeater held off by its pad."),
            ("pipeline_mod.webp", "MOD open along the bottom: the seven sources, the LFO's settings, and the knob it moves."),
            ("pipeline_cards.webp", "Every card open at once. Each card's colour marks what it is doing right now.")],
    quick=[
        "Put PiPELiNE in the MIDI FX slot of a software instrument track.",
        "Add cards and turn each one ON. Cards that are off pass notes straight through.",
        "Play. Each card's animation shows what it is doing to your notes.",
        "Press MIN on a card to fold it down to just its animation.",
    ],
    how=[
        ("Wires decide the order", "Each column starts from its own INPUT, and cards stacked in a column feed each other top to bottom. Drag from a card's right or bottom output to another card's left or top input to split a part into two chains or merge two into one. A card with nothing wired out of it goes straight to your instrument."),
        ("Locked to the host", "Anything rhythmic (repeats, arps, Euclidean patterns, sequencers, LFOs) follows the host's tempo and bar position, so it stays in time when you start playback mid-song."),
        ("Drag out MIDI", "Generators with a DRAG button (Brownian, Melodifier) let you drag what they made straight into your arrangement as a MIDI region, at your session's tempo."),
        ("CC output", "LFO, Envelope and Step Sequencer can send MIDI CC, pitch bend or channel pressure. In Logic these reach the instrument on the same track only."),
    ],
    groups=[
        ("NOTE CARDS", [
            ("INPUT", "C-2 to G8", "full", "Sets the key range PiPELiNE listens to. Notes inside the range go down the chain; notes outside skip it."),
            ("PADS FROM", "OFF or a note", "OFF", "Top bar. The 18 notes from here up are pads, one per grid cell in reading order: holding a pad holds that card off, and letting go brings it straight back. Pad notes never reach the instrument."),
            ("PRESET", "FACTORY / YOURS / SAVE AS", "-", "Top bar. 12 factory chains (such as NEO-SOUL MELODY, LO-FI STRUM, EUCLID POLYRHYTHM, HARMONY WANDER), your own saved ones, and SAVE AS to keep the current grid."),
            ("NOTE REPEATER", "1/1 to 1/64", "-", "Repeats each note at the chosen division. REPEATS, VEL RAMP and PITCH RAMP make the repeats fade, swell or climb."),
            ("RANDOMISER / TRANSPOSER", "0-100%", "-", "Remaps an input range to an output range and snaps the result to a key and scale. RANDOMISE AMOUNT adds controlled chaos."),
            ("CHORD TRIGGER", "-", "-", "One finger plays a whole chord in a key and style. Switch to PROGRESSION SEQUENCER to step through a progression."),
            ("HARMONIZER", "-", "-", "Adds up to two harmony voices (VOICE A / VOICE B) in key. ORIGINAL keeps or drops the note you played."),
            ("STRUMMER", "-", "-", "Spreads a chord out like a strum, UP, DOWN or RANDOM. NOTE GAP, ACCEL and VEL RAMP shape the strum."),
            ("ARPEGGIATOR", "-", "-", "Up, Down, Up-Down, Down-Up, As Played, Random or Chord patterns over 1-4 octaves, with GATE, SWING and HOLD."),
            ("QUANTIZER", "-", "-", "Pulls note timing towards a grid. STRENGTH sets how hard."),
            ("GLITCH", "-", "-", "Randomly stutters notes on a grid. CHANCE, RAMP, PITCH jumps and GATE set how wild it gets."),
        ]),
        ("GENERATORS", [
            ("BROWNIAN", "-", "-", "A random walk of notes in a key. BIAS leans it up or down, MAX STEP limits the leap, and LENGTH loops the walk every few bars."),
            ("MELODIFIER", "-", "-", "Draw or load a phrase in the piano-roll grid, then play it from held notes. EVOLVE and VARY change it a little every pass. COMPLEXITY thins the phrase one note at a time and brings back exactly the same notes when turned up; REMIX picks a new order. Thinned notes show as outlines."),
            ("EUCLIDEAN", "-", "-", "Five lanes of evenly spread rhythms. Each lane has STEPS, HITS, ROTATE and its own note."),
        ]),
        ("EXPRESSION CARDS", [
            ("GLIDE", "-", "-", "Portamento between notes, as pitch BEND or RETRIGGER, with a curve and per-voice channels. The SYNC key beside TIME locks the glide to a note value."),
            ("VIBRATO", "-", "-", "Per-note vibrato over MPE. DELAY and FADE let it creep in; HUMANIZE keeps the voices apart."),
            ("TUNER", "31 tunings", "-", "Plays in other tunings by bending each voice on its own channel. The TUNING menu is grouped by family: just intonation, ancient Greek, medieval and Renaissance meantones, Baroque well-temperaments, Arabic, Persian and Turkish scales, gamelan slendro and pelog, Thai, Highland bagpipe, the harmonic series and blues."),
            ("LFO", "-", "-", "A free or synced wave sent as CC, pitch bend or pressure. The SYNC key beside RATE switches between Hz and note values. LEARN maps it to a target."),
            ("ENVELOPE", "-", "-", "A drawn breakpoint shape fired by each note, sent as CC, pitch bend or pressure. The SYNC key beside LENGTH sets it in milliseconds or note values."),
            ("STEP SEQUENCER", "-", "-", "A bar of steps that gates velocity, notes or sends CC each step."),
        ]),
    ],
    tips=[
        "Strummer straight after Chord Trigger turns one finger into a strummed guitar part.",
        "Set PADS FROM to C1 and use the bottom keys to drop cards in and out live, like muting tracks.",
        "Brownian into Quantizer into Harmonizer makes endless in-key counter-melodies.",
        "MPE cards (Glide, Vibrato, Tuner) need an instrument that accepts one note per channel.",
    ],
    specs=[("Type", "MIDI FX (AU MIDI processor), VST3, Standalone"), ("Input", "MIDI"), ("Output", "MIDI, CC, pitch bend, pressure")],
),
# ---------------------------------------------------------------------------
dict(
    slug="prism", name="PRiSM", accent="#3D86D9", kind="mfx", motion="prism", dark=True,
    what="VOCAL HARMONISER",
    tagline="Sing in and play chords: every held key re-sings your voice at that pitch, from hard robotic tuning to natural correction.",
    intro=[
        "PRiSM is a vocal harmoniser driven by MIDI. Your voice comes in on the side chain; the chords you play "
        "decide the notes. Each held key becomes a new copy of your voice, tuned exactly to that pitch and placed "
        "across the stereo field, so a single take turns into a choir that follows your hands.",
        "The CRYSTAL tone rebuilds each voice from pure harmonics shaped by your vowels, for a clean, glassy "
        "sound. GRAIN keeps more of the original recording's texture.",
    ],
    images=[("prism_expanded.webp", "The full panel. Each voice is a curtain of light in the prism below."),
            ("prism_light.webp", "A chord in flight: one colour per voice."),
            ("prism_mod.webp", "MOD open along the bottom: the seven sources, the LFO's settings, and the knobs it moves.")],
    quick=[
        "In Logic, create a Software Instrument track and load PRiSM in the INSTRUMENT slot (AU MIDI-controlled Effects).",
        "In the plug-in window's header bar, choose your vocal track from Logic's Side Chain menu.",
        "Play the vocal and hold chords on the instrument track.",
        "Use LEAD to keep your own voice (DRY or TUNED) on top of the chord, or OFF for chord voices only.",
    ],
    how=[
        ("Presets", "12 factory settings in the PRESET menu in the header."),
        ("Voice from the side chain", "PRiSM listens to the side-chain input, not the track it sits on. The track itself only supplies the MIDI."),
        ("Pure tuning", "TUNING JUST tunes the chord voices to pure intervals against each other, so they ring together without beating."),
        ("Correction that knows when to let go", "With everything at 0 the lead snaps hard to each note. RETUNE, HUMANIZE, FLEX and PRESERVE each relax it in a different way, like a studio pitch corrector: slower, looser on long notes, free between notes, and keeping your vibrato. The chord voices follow the lead's natural movement around their own notes."),
        ("No dropouts", "The CRYSTAL voices follow the loudness of your voice rather than a pitch tracker, so breathy or quiet singing does not drop out."),
    ],
    groups=[
        ("TOP ROW", [
            ("LEAD", "OFF / DRY / TUNED", "TUNED", "Your own voice on top. DRY passes it untouched; TUNED snaps it to the nearest held note."),
            ("OCTAVE", "-2 to +2", "0", "Moves every chord voice up or down in octaves."),
            ("TONE", "CRYSTAL / GRAIN", "CRYSTAL", "How the voices are made: rebuilt from harmonics, or re-pitched from the recording."),
            ("TUNING", "JUST / EQUAL", "JUST", "Pure intervals between the voices, or standard equal temperament."),
            ("HOLD", "ON / OFF", "OFF", "Keeps the last chord sounding after you let go of the keys."),
            ("PRESERVE", "ON / OFF", "OFF", "Vibrato preserve: each note is judged from the centre of your vibrato and corrected there, so your own vibrato is kept."),
        ]),
        ("KNOBS", [
            ("RETUNE", "0-200 ms", "0", "How fast the pitch is pulled to its note: the error halves every RETUNE ms. 0 is the hard, robotic snap; each new phrase starts uncorrected."),
            ("HUMANIZE", "0-100%", "0", "Slows the correction on held notes only (up to 4x), so long notes keep their natural life while quick notes stay tight."),
            ("FLEX", "0-100%", "0", "Flex tune, for the lead: notes sung close to the target are corrected fully, but moves between notes (scoops, slides) are left alone. At 0 everything is corrected."),
            ("FORMANT", "-12 to +12 st", "0", "Shifts the vowel character without changing pitch."),
            ("GLIDE", "0-500 ms", "40", "Slides voices between notes when the chord changes."),
            ("DETUNE", "0-50 ct", "0", "Spreads the voices slightly out of tune for width."),
            ("VIBRATO", "-12 to +12", "0", "Deepens (+) or cuts (-) your own vibrato. +12 is just over twice as deep; cutting hands it back to normal correction."),
            ("SPREAD", "0-100%", "70", "How wide the voices are placed in stereo. The lowest voice stays centred."),
            ("LEAD VOL", "0-100%", "80", "Level of the lead voice."),
            ("CHORD VOL", "0-100%", "80", "Level of the chord voices."),
        ]),
    ],
    tips=[
        "Sing simple, sustained vowels: the clearer the vowel, the more crystalline the result.",
        "Close voicings with a JUST tuning sound the most like a glass choir.",
        "For a natural lead instead of the robot sound, try RETUNE 40, HUMANIZE 50, FLEX 30 and PRESERVE on (or the NATURAL CHOIR preset).",
        "For a dry stem of just the harmonies, set LEAD to OFF.",
    ],
    specs=[("Type", "AU MIDI-controlled effect (aumf), VST3, Standalone"), ("Input", "Side-chain audio + MIDI"), ("Output", "Stereo")],
),
# ---------------------------------------------------------------------------
dict(
    slug="borealis", name="BOREALiS", accent="#7B5FB0", kind="inst", motion="borealis", spectrum=True,
    what="ADDITIVE SYNTH",
    tagline="Build sounds from harmonics you can see as coloured light. Click to draw drones, or drop in audio to turn it into one.",
    intro=[
        "BOREALiS builds sound from harmonics, and shows each one as a frosted light at a fixed place across the "
        "window: low notes on the left, high on the right, coloured red to violet like the spectrum. A light only "
        "shines while it is playing, and its brightness is its volume.",
        "Click anywhere in the window to place a constant drone tone there. MIDI notes play on top of the drones. "
        "Drop an audio file on the window and BOREALiS finds its strongest pitches and adds them to the drone.",
    ],
    images=[("borealis_playing.webp", "A chord playing: each harmonic is a light at its own pitch."),
            ("borealis_from_vocal.webp", "A drone built from a dropped vocal recording."),
            ("borealis_mod.webp", "MOD open along the bottom: the seven sources, the LFO's settings, and the knobs it moves.")],
    quick=[
        "Load BOREALiS as a software instrument.",
        "Play a note and turn HARMONICS up to add more lights above it.",
        "Click in the light field to place drone tones. Higher clicks are louder.",
        "Drag an audio file onto the window to turn it into a drone.",
    ],
    how=[
        ("Presets", "12 factory sounds in the PRESET menu in the header."),
        ("Fixed map", "Every pitch has its own place on screen, so chords and drones are readable at a glance."),
        ("Drawn tones snap", "Clicked tones snap to the nearest semitone between C1 and C10."),
        ("Audio to drone", "A dropped file is scanned for up to 12 prominent semitones; when a pitch is already in the drone, the louder level wins."),
    ],
    groups=[
        ("SOUND", [
            ("HARMONICS", "1-64", "16", "How many harmonics each note has."),
            ("TILT", "0-200%", "100", "Brightness: how quickly upper harmonics fade."),
            ("ODD/EVEN", "-100 to +100%", "0", "Favour odd harmonics (hollow) or even ones (full)."),
            ("STRETCH", "0-100%", "0", "Pulls harmonics out of tune with each other for bell-like tones."),
            ("SHIMMER", "0-100%", "30", "Slow movement in each harmonic's level."),
            ("WIDTH", "0-100%", "60", "Stereo spread of the harmonics."),
        ]),
        ("PLAYING", [
            ("ATTACK", "up to 4000 ms", "40", "Fade-in time of each note."),
            ("RELEASE", "up to 8000 ms", "800", "Fade-out time of each note."),
            ("OCTAVE", "-2 to +2", "0", "Shifts MIDI notes by octaves."),
            ("DRAW", "ON / OFF", "ON", "Lets clicks in the window place drone tones."),
            ("DRONE", "ON / OFF", "ON", "Turns the drawn drone on or off."),
            ("DRONE LEVEL", "0-100%", "60", "Volume of the drone."),
            ("NOTE LEVEL", "0-100%", "80", "Volume of MIDI-played notes."),
        ]),
    ],
    tips=["Few harmonics with high STRETCH gives glassy bells.", "Drop a vocal or a field recording to make a drone in its key."],
    specs=[("Type", "Instrument (AU aumu), VST3, Standalone"), ("Input", "MIDI, audio files by drag and drop"), ("Output", "Stereo")],
),
# ---------------------------------------------------------------------------
dict(
    slug="quiver", name="QUiVER", accent="#01AF55", kind="fx", motion="quiver",
    what="DYNAMIC TREMOLO",
    tagline="A tremolo that only kicks in when you play hard, with squash, lift and gating working from the same threshold.",
    intro=[
        "QUiVER's tremolo follows your playing. Below the THRESHOLD the sound is untouched. Above it the wobble "
        "grows, and reaches MAX DEPTH once you are RANGE dB over. A soft KNEE eases it in, just like a "
        "compressor's. Soft passages stay still; accents shimmer.",
        "The same threshold drives a dynamics stage: squash your playing like a compressor, or lift it with "
        "upward expansion, plus swells, a gate and an EQ the tremolo can also move.",
    ],
    images=[("quiver_dyn_squash_trem.webp", "The main page. The jelly above the threshold line wobbles with the tremolo."),
            ("quiver_wobble.webp", "The jelly through one wobble: deeper the further over the line you play."),
            ("quiver_options.webp", "OPTIONS: the set-and-forget settings."),
            ("quiver_mod.webp", "MOD open along the bottom: the seven sources, the LFO's settings, and the knobs it moves.")],
    quick=[
        "Insert QUiVER on a guitar, keys or vocal track.",
        "Play, and lower THRESHOLD until your loudest notes start to wobble.",
        "Use RANGE and MAX DEPTH to set how deep the strongest notes go.",
        "Drag the THRESHOLD and RANGE lines in the animation to set them by eye.",
    ],
    how=[
        ("Depth from level", "How far over the threshold you play sets the depth. The knee makes the change gradual."),
        ("Play with vs set and forget", "The main page holds the controls you play with. OPTIONS holds the ones you set once."),
        ("Safe output", "A limiter at -0.1 dBFS sits at the end, so squash and lift settings can't clip."),
    ],
    groups=[
        ("TREMOLO", [
            ("THRESHOLD", "-60 to 0 dB", "-24", "Level where the tremolo starts."),
            ("KNEE", "0-24 dB", "6", "How gently the tremolo eases in around the threshold."),
            ("RANGE", "1-48 dB", "12", "How far over the threshold you must go to reach full depth."),
            ("MAX DEPTH", "0-100%", "100", "Deepest the tremolo will ever go."),
            ("SHAPE", "SINE / TRIANGLE / SQUARE", "SINE", "The LFO wave. The square is rounded so it doesn't click."),
            ("RATE", "0.1-20 Hz, or 1/1 to 1/128", "4 Hz", "The tremolo's speed. Its SYNC key switches the knob to note values locked to the host beat (1/1 to 1/128, triplets included); switch back and it returns to the free rate."),
            ("STEREO", "0-180°", "0", "Phase offset between left and right for a moving stereo image."),
            ("TREMOLO MOVES", "VOLUME / SQUASH / EQ", "VOLUME", "What the LFO wobbles: the level, the compressor, or the EQ."),
        ]),
        ("DYNAMICS", [
            ("DYNAMICS", "-100 to +100%", "0", "Left: squash, up to limiting and sag. Right: lift quiet parts up (to +12 dB)."),
            ("SWELL", "OFF / AUTO / PER NOTE", "OFF", "Fades notes in. SWELL IN and SWELL OUT set the times."),
            ("GATE", "-90 to -20 dB", "-90 (off)", "Closes below this level, with its own GATE RELEASE."),
            ("EQ", "-100 to +100%", "0", "One-knob tone: darker to the left, brighter to the right."),
            ("MIX", "0-100%", "100", "Parallel blend of the dynamics stage."),
        ]),
        ("OPTIONS", [
            ("DETECT", "PEAK / RMS", "PEAK", "How level is measured, with its own ATTACK and RELEASE."),
            ("ENVELOPE", "ANALOG / ADAPTIVE / COMBO", "ANALOG", "How the dynamics react: fixed times, or times that follow your playing."),
            ("PHYSICS", "WOBBLY / STABLE / TWITCHY", "STABLE", "How springy the squash and the tremolo depth feel."),
            ("EQ MODE", "MANUAL / SHIFTY", "MANUAL", "SHIFTY makes the EQ move with your dynamics."),
            ("TILT", "-12 to +12 dB", "0", "Tilts what the detector hears, so bass or treble triggers it more."),
            ("SIDECHAIN", "INTERNAL / EXTERNAL", "INTERNAL", "Trigger from another track."),
            ("DUSTY", "ON / OFF", "OFF", "A touch of overdrive."),
            ("OUTPUT", "-24 to +12 dB", "0", "Final level."),
        ]),
    ],
    tips=["Sync to 1/8 with a SQUARE shape on picked chords for a stuttering accent effect.", "TREMOLO MOVES: EQ with a slow rate gives a gentle auto-wah on loud notes only."],
    specs=[("Type", "Audio effect (AU aufx), VST3, Standalone"), ("Input", "Mono or stereo, optional side chain"), ("Output", "Stereo")],
),
# ---------------------------------------------------------------------------
dict(
    slug="reverie", name="REVERiE", accent="#F28583", kind="fx", motion="reverie",
    what="REVERB, DELAY + LOOPER",
    tagline="A reverb, delay or pitch-stepped echo beside a looper that's always recording, on one clock you can slow down for lo-fi.",
    intro=[
        "REVERiE has three cards. WET is a reverb, a delay, or SLIP (a pitch-stepped echo). LOOP is a tiny "
        "looper that is always recording, so pressing ON catches what you just played. CLOCK sits between "
        "them and sets the sample rate both run at: lower it and everything gets longer, darker and grittier.",
        "ROUTING decides whether the wet channel hears your input, the loop, or both, so the two can feed each "
        "other.",
    ],
    images=[("reverie_reverb_listening.webp", "WET, CLOCK and LOOP side by side."),
            ("reverie_options.webp", "OPTIONS: sync, spread, trails, tone and more."),
            ("reverie_reverb_spring.webp", "REVERB with MODIFY at the top: the spring."),
            ("reverie_motion.webp", "How each card's shape moves as it plays."),
            ("reverie_mod.webp", "MOD open along the bottom: the seven sources, the LFO's settings, and the knobs it moves.")],
    quick=[
        "Insert REVERiE on any track and play.",
        "Pick a WET mode and set its TIME and MODIFY.",
        "Tap the LOOP footswitch to catch the last couple of seconds as a loop. Press CATCH to grab a new one over it.",
        "Lower CLOCK for longer, lo-fi time.",
    ],
    how=[
        ("Footswitches", "Each card's ON button is a footswitch: tap to toggle, hold for a moment to FREEZE (WET) or DUB (LOOP) only while held."),
        ("Touch pads", "Each animation is an XY pad. Drag to move two controls at once; hold SHIFT for fine moves; double-click to reset."),
        ("Everything smoothed", "Mode changes, freezes, overdubs and routing changes crossfade, so nothing clicks."),
        ("Always listening", "The looper's memory records all the time, even while a loop plays, so a new catch starts at once. Each catch slides its ends a few milliseconds onto the quietest moments, so loops start and end cleanly."),
    ],
    groups=[
        ("WET", [
            ("MODE", "REVERB / DELAY / SLIP", "REVERB", "Reverb goes from multi-tap echoes to a smeared wash, and at the top of MODIFY into a spring; delay changes time without bending pitch; slip echoes in semitone steps."),
            ("TIME", "0-100, or 1/16 to 4 bars", "50", "Size or delay time. Its SYNC key switches the knob to note values locked to the host tempo (DELAY and SLIP; REVERB ignores sync, so the key dims)."),
            ("MODIFY", "0-100", "38", "Mode-dependent: smear, feedback or pitch step. In REVERB, 0-75 smears echoes into a wash and 75-100 blends the wash into the BB DSP measured spring (TONE picks DARK to BRIGHT, TIME sets its decay)."),
            ("WET MIX", "0-100%", "100", "Level of the wet channel."),
            ("FREEZE", "ON / OFF", "OFF", "Holds the current wet sound."),
        ]),
        ("CLOCK", [
            ("CLOCK", "0-100", "100", "Shared sample rate in semitone steps. Lower = longer and grittier."),
            ("ROUTING", "IN / IN + LOOP / LOOP", "IN + LOOP", "What the wet channel hears."),
            ("MIX", "0-100%", "50", "Dry against effect."),
        ]),
        ("LOOP", [
            ("MODE", "ENV / TAPE / STRETCH", "TAPE", "Env slice-repeats; tape plays at octave speeds; stretch slows time without pitch (noon holds)."),
            ("LENGTH", "0-100, or 1/16 to 4 bars", "100", "Loop length. Its SYNC key switches the knob to note values locked to the host tempo."),
            ("MODIFY", "0-100", "69", "Mode-dependent: slices, speed or stretch."),
            ("LOOP MIX", "0-100%", "100", "Level of the loop."),
            ("CATCH", "-", "-", "Catches a fresh loop over the one playing, crossfaded with no gap; with the loop off it switches it on. With SYNC set and the host playing it takes the bar just ended (if pressed early) or waits for the next line, and blinks while waiting."),
            ("OVERDUB", "ON / OFF", "OFF", "Records new playing into the loop."),
            ("REFRESH", "ON / OFF", "ON", "While overdubbing, each pass replaces what was there, so the loop stays a fresh echo of what you play instead of piling up into a wash. Switch off to layer, with FADE setting how much each pass keeps."),
        ]),
        ("OPTIONS", [
            ("SPREAD / WIDTH", "-", "-", "Stereo spread of each channel and the overall width."),
            ("TRAILS", "ON / OFF", "ON", "Let the wet tail ring out when bypassed."),
            ("TONE / FADE", "0-100%", "100", "Darkens the wet channel (and moves the spring from DARK to BRIGHT); with REFRESH off, FADE sets how much of the old loop each overdub pass keeps (0 erases it)."),
            ("BOUNCE", "OFF or a target", "OFF", "Automatically ramps one control with a chosen shape and depth."),
            ("SMOOTH CLOCK, DRY KILL, DIRECT", "-", "-", "Glide the clock, remove the dry signal, or send dry straight to the output."),
            ("OUTPUT", "-24 to +12 dB", "0", "Final level."),
        ]),
    ],
    tips=["Catch a loop, then set ROUTING to LOOP and FREEZE the reverb for an instant ambient bed.", "Leave REFRESH on and OVERDUB held for a loop that always follows what you just played.", "A low CLOCK on the delay gives dark, tape-like echoes.", "Try the SPRING HAZE and DARK SPRING presets, then FREEZE the spring for a dripping pad."],
    specs=[("Type", "Audio effect (AU aufx), VST3, Standalone"), ("Input", "Mono or stereo"), ("Output", "Stereo")],
),
# ---------------------------------------------------------------------------
dict(
    slug="blip", name="BLiP", accent="#7B89B7", kind="mfx", motion="blip",
    what="GENERATIVE LOOPER",
    tagline="Always listening: up to four lanes play back stuttered, reversed and pitched fragments of what you just played, in time.",
    intro=[
        "BLiP never asks you to press record. It listens all the time, and up to four lanes keep pulling short "
        "fragments out of that memory and playing them back on the beat: some reversed, some pitched, some "
        "stuttered, each lane on its own rhythm. Keep playing and the collage keeps following you.",
        "In COLLAGE mode fragments come from anywhere in the last few seconds. In AUTO-CATCH mode BLiP catches "
        "a whole phrase every so often and the lanes rearrange that phrase like a loop that keeps reshuffling "
        "itself. Every roll of the dice comes from a seed, so the same settings give the same collage, and "
        "REMIX gives a new one.",
        "BLiP is played from MIDI too: notes trigger stutter pads, performance moves and the transport, and any "
        "control can learn a MIDI CC.",
    ],
    images=[("blip_page_four_lanes.webp", "MAIN beside four lane cards, each in its own colour with its FX, step editor and ring."),
            ("blip_stutter.webp", "COMPLEXITY up: each lane's step editor shows how many times each step stutters."),
            ("blip_autocatch.webp", "AUTO-CATCH: the outer ring is the caught phrase, with each lane's place in it lit."),
            ("blip_learn.webp", "Right-click any control to learn a MIDI CC; learned controls show a small diamond."),
            ("blip_minimized.webp", "Every card minimised to its ring."),
            ("blip_motion.webp", "The memory dashes turning in waves."),
            ("blip_mod.webp", "MOD open along the bottom: the seven sources, the LFO's settings, and the knobs it moves.")],
    quick=[
        "In Logic, insert BLiP on an audio track (AU MIDI-controlled Effects). To play its pads, pick a MIDI track in the plug-in header's Side Chain menu.",
        "Play. After a moment the lanes start answering with fragments of what you played.",
        "Set LENGTH for the fragment size and LANES for how many voices answer.",
        "Press REMIX until you like what you hear; raise COMPLEXITY and REPEATS for more stutter, or drag steps in a lane's step editor.",
        "Switch MODE to AUTO-CATCH, or press CATCH, to rearrange one phrase instead of the last few seconds.",
    ],
    how=[
        ("Always listening", "Memory holds about a minute. SOFTEN gently rounds off hard hits on the way in, so fragments that start on a drum hit don't click. Every cut is moved to the quietest moment nearby."),
        ("Lanes", "Each lane rolls its own dice and runs on its own grid, offset from the others so they interlock. More lanes thicken the collage rather than just making it louder."),
        ("Step patterns", "Each lane follows a pattern of STEPS. A step plays its fragment through, or stutters its opening 2 to REPEATS times. COMPLEXITY adds or removes stutters one step at a time, and turning it back brings back exactly the same ones. MUTATE nudges the pattern; EVOLVE lets it mutate by itself each bar."),
        ("KEY SAFE", "With KEY SAFE on, pitched fragments only go up an octave, up a fifth or down a fifth, so they always fit. Off, any semitone within an octave."),
        ("AUTO-CATCH", "At each bar line there is a CATCH % chance of catching the PHRASE just played. The new phrase takes over without a gap while fragments of the old one finish. FREEZE stops memory listening, so BLiP keeps playing with what it has."),
        ("Locked to the host", "Fragments and steps land on the host's beat lines and stay in place across stops, starts and jumps. With the host stopped, BLiP keeps going at the host tempo."),
    ],
    groups=[
        ("COLLAGE", [
            ("MODE", "COLLAGE / AUTO-CATCH", "COLLAGE", "Fragments from the last REACH seconds, or from one caught phrase."),
            ("LANES", "1-4", "2", "How many lanes answer."),
            ("STEPS", "2 / 4 / 8 / 16", "8", "Length of each lane's step pattern."),
            ("LENGTH", "1/32 to 2 BARS", "1/4", "Fragment length, on the beat grid."),
            ("PHRASE", "1/2 to 8 BARS", "2 BARS", "AUTO-CATCH: how much is caught."),
            ("KEY SAFE", "ON / OFF", "ON", "Keeps pitched fragments consonant."),
            ("SOFTEN", "ON / OFF", "ON", "Rounds off hits on the way into memory."),
            ("VARY", "0-100%", "30", "Wanders fragment and phrase lengths, always snapping back to note values."),
            ("REACH S", "1-60 s", "8", "COLLAGE: how far back fragments may come from."),
            ("REVERSE", "0-100%", "20", "Chance a fragment plays backwards."),
            ("PITCH", "0-100%", "25", "Chance a fragment is pitched."),
            ("CATCH", "0-100%", "25", "AUTO-CATCH: chance per bar of catching a new phrase."),
        ]),
        ("PATTERN", [
            ("COMPLEXITY", "0-100%", "40", "How many steps stutter."),
            ("REPEATS", "2-16", "4", "The most a step can stutter."),
            ("EVOLVE", "0-100%", "0", "Chance per bar that each lane's pattern mutates by itself."),
            ("REMIX", "-", "-", "New seed: new collage dice and new patterns."),
            ("MUTATE", "-", "-", "Nudges stuttering steps up or down by one."),
            ("CATCH (button)", "-", "-", "Catches the PHRASE just played (just after a bar line), or waits for the next bar line. Switches to AUTO-CATCH."),
            ("FREEZE", "ON / OFF", "OFF", "Memory stops listening."),
        ]),
        ("COLOUR", [
            ("WOBBLE", "0-100%", "0", "Tape wow and flutter on the collage."),
            ("TONE", "0-100%", "50", "Low-pass left of noon, high-pass right, straight at noon."),
            ("SPACE", "0-100%", "0", "Reverb send for the collage."),
            ("DECAY S", "0.5-20 s", "3", "Reverb length."),
            ("SPRING", "ON / OFF", "OFF", "Swaps the hall for the BB DSP measured spring. A SPRING TONE switch (BRIGHT / DARK) appears while it is on."),
            ("MIX", "0-100%", "50", "Dry against collage. The dry sound is never coloured."),
            ("VOLUME DB", "-24 to +6 dB", "0", "Output level."),
        ]),
        ("EACH LANE", [
            ("ON / MIN", "-", "-", "ON plays the lane (off mutes it); MIN folds the card down to its ring. Cards appear for as many lanes as LANES."),
            ("LENGTH", "MAIN or 1/32 to 2 BARS", "MAIN", "The lane's own fragment length, or the main one."),
            ("LEVEL DB", "-24 to +6 dB", "0", "Lane level."),
            ("FX", "see list", "OFF", "SPEED, STOPPER, STRETCH, PITCHER, FILTER, DESTROYER, DROPPER, MOSAIC, ARP, HAZE or ECHOES."),
            ("AMOUNT", "0-100%", "50", "How strong the FX is."),
            ("FX %", "0-100%", "50", "Which steps get the FX. They're picked once per seed, so the FX falls in a repeating rhythm."),
            ("STEP EDITOR", "drag / click", "-", "Each step is a column of small squares, one per repeat. Drag a column to set it; click to lock it (a square appears under it) so REMIX, MUTATE and COMPLEXITY leave it alone. Outlined squares are held back by COMPLEXITY or REPEATS; the playing step lights in the lane's colour."),
        ]),
        ("MIDI PADS (ROOT C3)", [
            ("C3 to D4", "-", "-", "Density ladder: while held, every step stutters 2 to 16 times (highest key wins)."),
            ("C2 to G2", "-", "-", "While held: ALL FX, REVERSE, OCTAVE UP, OCTAVE DOWN, FREEZE, DRY ONLY, COLLAGE ONLY, and a fresh CATCH."),
            ("G#1 / A1 / A#1 / B1", "-", "-", "MUTATE, REMIX, FREEZE (toggle), CATCH."),
            ("PADS", "C1 to C6", "C3", "Header menu: moves the whole pad layout."),
            ("Learn MIDI CC", "right-click", "-", "Right-click any control, then move a knob on your controller. Saved with the session."),
        ]),
    ],
    tips=["Letting go of every pad puts every setting back exactly as it was, so pads are safe to play live.",
          "One lane, LENGTH 1/16, COMPLEXITY high and KEY SAFE on turns a held chord into a stuttering arpeggio.",
          "AUTO-CATCH with PHRASE 1 BAR and CATCH 0 keeps rearranging one bar until you press CATCH again.",
          "Start from a preset: GENTLE SHIMMER, GLITCH ROLLS and SPRING SPLASH are collages; PHRASE LOOPER, STUTTER GROOVE and FROZEN MOSAIC use AUTO-CATCH. Presets never touch ON, PADS, VOLUME, MIDI learn or what is in memory.",
          "Lock a lane's downbeat step in the step editor, then REMIX freely: the groove keeps its anchor.",
          "Patterns, locks and MIDI learn are saved with the session; what BLiP has heard and caught is not."],
    specs=[("Type", "MIDI-controlled effect (AU aumf), VST3, Standalone"), ("Memory", "About 64 s"), ("Lanes", "1-4"), ("Output", "Stereo")],
),

# ---------------------------------------------------------------------------
dict(
    slug="ionise", name="iONiSE", accent="#476A6F", kind="fx", motion="ionise",
    what="GAS-TUBE FUZZ",
    tagline="A gated, buzzing fuzz from a modelled plasma tube that only lights up when your signal is loud enough.",
    intro=[
        "iONiSE models a gas discharge tube. The tube stays dark until your signal crosses its strike voltage, "
        "then it lights up and holds a constant level until the signal falls back below the hold point. The "
        "result is a hard, buzzing, gated fuzz that tracks your dynamics in a way no clipper does.",
        "Every edge is placed to a fraction of a sample, so the fuzz stays free of digital fizz.",
    ],
    images=[("ionise_burning.webp", "The tube lit by a loud note."), ("ionise_options.webp", "OPTIONS: tube behaviour."),
            ("ionise_sputter.webp", "SPUTTER randomising each strike."),
            ("ionise_mod.webp", "MOD open along the bottom: the seven sources, the LFO's settings, and the knobs it moves.")],
    quick=["Insert iONiSE on drums, bass or guitar.", "Raise GAIN until the tube lights on every hit.", "Lower VOLTAGE to turn the tube into a gate that passes your signal's shape.", "Use BLEND to mix the dry signal back."],
    how=[
        ("Strike and hold", "The tube only lights above the strike level and only goes dark below the hold level, so it buzzes and gates naturally."),
        ("Drum friendly", "CLEAN GATE, SUSTAIN and a 3-band EQ make it work well on drum buses."),
        ("One sample of latency", "The dry path is delayed by the same amount, so BLEND never phases."),
    ],
    groups=[
        ("MAIN", [
            ("TUBE", "XENON / NEON / ARGON", "XENON", "The voicing of the tube."),
            ("GAIN", "0-48 dB", "24", "Drive into the tube."),
            ("VOLTAGE", "0-100%", "100", "Low settings let the signal's shape through, like a gate."),
            ("SPUTTER", "0-100%", "30", "Randomises the strike level each half-cycle."),
            ("COLOUR", "0-100%", "55", "Tone of the filter after the tube."),
            ("FILTER", "LOW / BAND / HIGH", "LOW", "Filter type."),
            ("OCTAVE", "OFF / DOWN / UP", "OFF", "Adds an octave."),
            ("BLEND", "0-100%", "100", "Dry against plasma."),
            ("VOLUME", "-36 to +12 dB", "0", "Output level."),
        ]),
        ("EXTRAS", [
            ("SUSTAIN / OVER-SAT", "ON / OFF", "OFF", "Longer notes, or even more saturation."),
            ("CLEAN GATE", "ON / OFF", "OFF", "Gates the output, with GATE HOLD time."),
            ("EQ LOW / MID / HIGH", "-12 to +12 dB", "0", "3-band EQ; CLEAN EQ applies it to the dry too."),
            ("TREMOLO", "ON / OFF", "OFF", "TREM RATE and TREM DEPTH; past 50% it becomes ring mod. Negative depth swings between dry and plasma. DYNAMIC follows your playing."),
        ]),
        ("OPTIONS", [
            ("JITTER, CRACKLE, SPIT", "0-100%", "-", "Unstable arc behaviour."),
            ("RESONANCE", "0-100%", "20", "Filter resonance."),
            ("STEREO", "0-100%", "30", "Left and right tubes behave differently."),
            ("LOW CUT", "Hz", "80", "Cuts lows before the tube."),
            ("DIRT", "ON / OFF", "OFF", "Extra grit."),
        ]),
    ],
    tips=["On drums, short GATE HOLD with SUSTAIN off gives tight, explosive hits.", "OCTAVE UP with SPUTTER at 60% makes a broken-synth lead."],
    specs=[("Type", "Audio effect (AU aufx), VST3, Standalone"), ("Latency", "1 sample"), ("Output", "Stereo")],
),
# ---------------------------------------------------------------------------
dict(
    slug="ripple", name="RiPPLE", accent="#519E8A", kind="fx", motion="ripple",
    what="WATERY VIBRATO + FILTER",
    tagline="Random, liquid pitch movement that never repeats, and a low-pass gate that closes as notes fade.",
    intro=[
        "RiPPLE moves a short delay line with random steps at random times, smoothed so they flow. The result "
        "is a seasick, watery vibrato that never repeats. After it, a low-pass gate opens with your playing and "
        "closes as notes fade, so tails go dark and soft.",
    ],
    images=[("ripple_default.webp", "A box floating on the water: it bobs with the pitch movement."),
            ("ripple_motion.webp", "The water over time."), ("ripple_wide_deep.webp", "Deep and wide."),
            ("ripple_mod.webp", "MOD open along the bottom: the seven sources, the LFO's settings, and the knobs it moves.")],
    quick=["Insert RiPPLE on guitar, keys or vocals.", "Set RATE for how often the pitch wanders and DAMP for how smoothly.", "DEPTH sets how far it bends.", "LPG sets how much the filter opens and closes with your playing."],
    how=[("Random, not an LFO", "There is no repeating wave. Each move goes to a new random place."), ("Low-pass gate", "Loud playing opens the filter; FLOOR sets how far it closes; RELEASE how fast.")],
    groups=[
        ("MAIN", [
            ("RATE", "0-100%", "40", "How often a new random step arrives (every 3 s up to every 15 ms)."),
            ("DAMP", "0-100%", "40", "How smoothly the steps glide (3 ms to 1 s)."),
            ("DEPTH", "0-100%", "35", "How far the pitch bends."),
            ("LPG", "0-100%", "60", "How strongly the low-pass gate follows your playing."),
            ("MIX", "0-100%", "70", "Dry against wet."),
            ("VOLUME", "-24 to +12 dB", "0", "Output level."),
        ]),
        ("OPTIONS", [
            ("INPUT", "PAD / NORMAL / BOOST", "NORMAL", "Input level into the circuit."),
            ("CLOCK", "HI-FI / VINTAGE / LO-FI", "VINTAGE", "Darkness of the delay line."),
            ("LPG FLOOR", "Hz", "400", "How far the filter closes."),
            ("LPG RELEASE", "ms", "80", "How quickly it closes."),
            ("STEREO", "0-100%", "25", "Left and right wander apart."),
        ]),
    ],
    tips=["Low RATE, high DAMP, MIX 100% gives slow, drunk tape drift.", "Fast RATE with low DAMP is a broken, fluttering vibrato."],
    specs=[("Type", "Audio effect (AU aufx), VST3, Standalone"), ("Output", "Stereo")],
),
# ---------------------------------------------------------------------------
dict(
    slug="inhale", name="iNHALE", accent="#7EB09B", kind="fx", motion="inhale",
    what="REVERSE REVERB",
    tagline="Live reverse reverb: every sound gets a swell that rises into it and lands right on the note.",
    intro=[
        "Classic reverse reverb means bouncing, flipping, reverbing and flipping again. iNHALE does it live. "
        "Every sound gets a reversed tail that swells up into it, so the reverb rises and finishes on the hit.",
        "Because a swell has to start before the note, iNHALE delays its output by a whole number of bars. "
        "The MOVE EARLIER readout tells you how many; move your region that many bars earlier and it lines up "
        "perfectly.",
    ],
    images=[("inhale_default.webp", "The swell grows from a circle into a square while it breathes in."),
            ("inhale_motion.webp", "One breath, frame by frame."), ("inhale_ducked.webp", "Ducked under the dry signal."), ("inhale_spring.webp", "TAIL set to SPRING."),
            ("inhale_mod.webp", "MOD open along the bottom: the seven sources, the LFO's settings, and the knobs it moves.")],
    quick=["Insert iNHALE and set LENGTH for how long the swell is.", "Read MOVE EARLIER (in bars).", "Move the audio region that many bars earlier.", "Play from the top. The swell lands on each note."],
    how=[
        ("Zero reported latency", "iNHALE reports no latency and instead delays by whole bars, which keeps everything musical and simple to fix."),
        ("Change while stopped", "The bar delay only changes while the transport is stopped."),
        ("Ducking", "DUCK pushes the swell down under the plugin's own input, so the dry note stays clear."),
    ],
    groups=[
        ("MAIN", [
            ("MODE", "SYNC / FREE", "SYNC", "Swell length in note values or in ms (TIME)."),
            ("LENGTH", "note values", "-", "How long the swell is."),
            ("TAIL", "HALL / PLATE / BLOOM / SPRING", "HALL", "The character of the reverb. SPRING is the BB DSP measured spring, played backwards, so its drips and chirps swell into the note."),
            ("GAP", "ms", "0", "Silence between the swell's end and the note."),
            ("CURVE", "0-100%", "50", "Shape of the rise."),
            ("TONE", "0-100%", "60", "Brightness. With the SPRING tail it slides from the DARK spring (0) to the BRIGHT one (100)."),
            ("WIDTH", "0-100%", "70", "Stereo width; the shape splits in two."),
            ("MIX", "0-100%", "50", "Dry against swell."),
            ("VOLUME", "-24 to +12 dB", "0", "Output level."),
        ]),
        ("DUCK", [
            ("DUCK", "0-100%", "0", "How much the swell is pushed down."),
            ("THRESHOLD", "-60 to 0 dB", "-30", "Level that triggers the duck."),
            ("RELEASE", "ms", "300", "How fast the swell recovers."),
        ]),
    ],
    tips=["Set MIX to 100% on a send for a pure, pre-echo swell under the dry track.", "BLOOM tail with a short GAP is great on vocals before each phrase.", "The REVERSE SPRING and DARK DRIP presets give a backwards spring splash into every hit."],
    specs=[("Type", "Audio effect (AU aufx), VST3, Standalone"), ("Delay", "Whole bars, up to 32 s"), ("Output", "Stereo")],
),
# ---------------------------------------------------------------------------
dict(
    slug="interlude", name="iNTERLUDE", accent="#F26419", kind="fx", motion="interlude",
    what="GAP REVERB",
    tagline="Reverb that stays out of the way while you play and blooms in the gaps between phrases.",
    intro=[
        "iNTERLUDE ducks its own reverb under your playing, but looks half a second ahead. That means it can "
        "start rising before a phrase ends instead of popping on after, and fall away just before the next "
        "phrase starts. Vocals and leads stay dry and clear; the space blooms in the gaps.",
    ],
    images=[("interlude_default.webp", "Main page: when to rise, when to fall."),
            ("interlude_reverb_page.webp", "The REVERB page."), ("interlude_spring_dark_main.webp", "SPACE on SPRING: the BRIGHT / DARK switch appears."),
            ("interlude_motion.webp", "The reverb shape across a phrase."),
            ("interlude_mod.webp", "MOD open along the bottom: the seven sources, the LFO's settings, and the knobs it moves.")],
    quick=["Insert iNTERLUDE on a vocal or lead.", "Set THRESHOLD so phrases count as playing and gaps as quiet.", "GAP sets how long a silence must be to count.", "RISE sets how early the reverb starts coming up."],
    how=[
        ("500 ms lookahead", "iNTERLUDE reports a fixed 500 ms latency, which your host compensates. RISE and GAP share that window."),
        ("RISE dims", "If RISE + GAP don't fit in the lookahead, RISE is shortened and its knob dims to show it."),
        ("Four spaces", "ROOM, HALL and PLATE are dense reverbs. SPRING is the BB DSP spring, modelled on measurements of a real tape-echo spring tank: drips every 38.5 ms, highs arriving late in a chirp, BRIGHT or DARK. SIZE, DRIP, DAMPING, MOD and DECAY nudge the spring around its measured settings."),
    ],
    groups=[
        ("MAIN", [
            ("THRESHOLD", "-70 to 0 dB", "-40", "Level that counts as playing."),
            ("GAP", "50-450 ms", "250", "How long quiet must last to count as a gap."),
            ("RISE", "10-450 ms", "180", "How early before the phrase ends the reverb starts coming up."),
            ("ATTACK", "10-3000 ms", "400", "How long the fade-in lasts; it can run on into the gap."),
            ("FALL", "5-450 ms", "80", "How fast it ducks before the next phrase."),
            ("DUCK", "0-100%", "100", "How far the reverb is pushed down while you play."),
            ("BLOOM", "0-1500 ms", "0", "Makes the reverb swell after each sound."),
            ("MIX / VOLUME", "% / dB", "50 / 0", "Wet level and output."),
        ]),
        ("REVERB PAGE", [
            ("SPACE", "ROOM / HALL / PLATE / SPRING", "HALL", "The reverb type."),
            ("SPRING (tone)", "BRIGHT / DARK", "BRIGHT", "Shown only when SPACE is SPRING. DARK arrives later (about 49 ms) and duller, with a faint direct leak."),
            ("DECAY, SIZE, PREDELAY", "-", "4 s", "Length and size of the space."),
            ("DAMPING, DIFFUSION, EARLY", "0-100%", "-", "How the space sounds."),
            ("MOD DEPTH / MOD RATE", "% / 0.1-5 Hz", "30 / 0.8", "Gentle movement in the tail."),
            ("LOW CUT / HIGH CUT", "Hz / kHz", "150 / 6", "Tone of the wet signal."),
            ("BASS DECAY", "0.5-2x", "1x", "How long lows ring compared with highs (dimmed for SPRING, which has no separate bass)."),
            ("DRIP", "0-100%", "50", "Spring only: the splashy drip."),
        ]),
    ],
    tips=["Long DECAY with DUCK at 100% gives huge spaces that never wash out the words.", "SPRING on DARK with high DRIP is a dub-style gap fill; BRIGHT is surf guitar."],
    specs=[("Type", "Audio effect (AU aufx), VST3, Standalone"), ("Latency", "500 ms (reported)"), ("Output", "Stereo")],
),
# ---------------------------------------------------------------------------
dict(
    slug="twirl", name="TWiRL", accent="#A4243B", kind="fx", motion="twirl",
    what="LO-FI CHORUS + VIBRATO",
    tagline="Chorus, vibrato and a fake rotary speaker from one wobbly delay chip, with a HAVOC switch.",
    intro=[
        "TWiRL is a tiny digital delay line that bends pitch as its clock speeds up and slows down. Short "
        "OFFSET gives chorus and vibrato, long OFFSET gives warped slapback. Stomp HAVOC and the speed leaps to "
        "16 Hz like a rotary speaker spinning up, and coasts back down when you let go.",
        "GRIT models the chip's character: companding, a sample clock that slows on long delays, fewer bits "
        "and a little hiss.",
    ],
    images=[("twirl_default.webp", "The shape tumbles with the LFO; its distance from the dry square is the delay."),
            ("twirl_motion.webp", "One LFO cycle."), ("twirl_havoc.webp", "HAVOC engaged."),
            ("twirl_mod.webp", "MOD open along the bottom: the seven sources, the LFO's settings, and the knobs it moves.")],
    quick=["Insert TWiRL on guitar or keys.", "MIX at 50% for chorus, 100% for vibrato.", "Set SPEED and DEPTH.", "Press HAVOC for the rotary rush."],
    how=[("Pitch from the clock", "DEPTH moves the chip's clock up to an octave either way, so it bends like real tape or a bucket-brigade."),
         ("HAVOC RAMP", "RAMP sets how long it takes to spin up; it coasts down 1.5 times slower, like a rotor."),
         ("Synced", "SPEED's SYNC key locks the LFO to the host's beat and bar position, at note values from 4 bars to 1/128.")],
    groups=[
        ("MAIN", [
            ("OFFSET", "0-100% (1.5-90 ms)", "35", "Delay time: chorus at the short end, slapback at the long end."),
            ("SPEED", "0-100% (0.05-10 Hz), or 4 bars to 1/128", "35", "LFO rate. Its SYNC key switches the knob to note values locked to the host beat; switch back and it returns to the free speed."),
            ("DEPTH", "0-100%", "50", "How far pitch bends (up to an octave)."),
            ("MIX", "0-100%", "50", "Dry against wet. 100% is pure vibrato."),
            ("WAVE", "TRIANGLE / SQUARE / RANDOM", "TRIANGLE", "LFO shape. Square and random are slewed for bleep-bloops."),
            ("TONE", "FULL / HI-CUT", "FULL", "Full range or darker."),
            ("HAVOC", "ON / OFF", "OFF", "Maximum speed. HAVOC MODE: LATCH or HOLD."),
        ]),
        ("EXTRAS", [
            ("RAMP", "0-999 ms", "700", "HAVOC spin-up time."),
            ("FEEDBACK", "0-100%", "0", "Repeats."),
            ("GRIT", "0-100%", "40", "Chip character."),
            ("STEREO", "0-100%", "0", "Left and right out of phase."),
            ("VOLUME", "-24 to +12 dB", "0", "Output level."),
        ]),
    ],
    tips=["RANDOM wave at slow SPEED with MIX 100% is a warped-tape wobble.", "Long OFFSET, FEEDBACK 40% and GRIT high is a broken toy delay."],
    specs=[("Type", "Audio effect (AU aufx), VST3, Standalone"), ("Output", "Stereo")],
),
# ---------------------------------------------------------------------------
dict(
    slug="hiraeth", name="HiRAETH", accent="#7B89B7", kind="fx", motion="hiraeth",
    what="SWELL, TAPE + CHORUS CHAIN",
    tagline="A Hopelandic-inspired nostalgia playground: bowed swells into tape emulation into a chorus that disintegrates into a reverb.",
    intro=[
        "HiRAETH chains three effects that each change the longer a note lives. BOW removes your pick attack "
        "and swells notes in like a bowed string. FADE ages a note as it rings, from fresh to worn tape. "
        "DiSiNTEGRATE starts as a chorus and melts into a wash.",
        "Each card has its own ON switch and can be minimised, so you can use one, two or all three.",
    ],
    images=[("hiraeth_default.webp", "BOW, FADE and DiSiNTEGRATE side by side."),
            ("hiraeth_motion.webp", "Each card's shape across a note's life."), ("hiraeth_glacier.webp", "The GLACIER preset."),
            ("hiraeth_mod.webp", "MOD open along the bottom: the seven sources, the LFO's settings, and the knobs it moves.")],
    quick=["Insert HiRAETH on guitar, keys or vocals.", "Pick a preset, or switch cards on one at a time.", "Hold notes: each card shows what it is doing as the note ages.", "Set OUTPUT in the header."],
    how=[
        ("Lookahead attack removal", "BOW looks 6 ms ahead to dip the gain before each pick attack, then swells the note in."),
        ("Ages with time", "FADE and DiSiNTEGRATE count each note's age by NOTE, PHRASE or BAR (from the host's position). A rest resets the clock, so a note after a pause always starts fresh."),
        ("Hears every new note", "New-note ears listen for every new note (a fresh attack, a new pitch played legato, a quieter note after a loud one) and restart the clock right on its attack. The chain runs 10 ms behind to do this, and reports it so your DAW lines everything up."),
        ("Low end stays put", "DiSiNTEGRATE keeps everything below LOW HZ centred and un-chorused."),
        ("BLOOM goes last", "The cards run in series, but BOW's BLOOM reverb is mixed in after DiSiNTEGRATE, lined up with the note, so you never get reverb into a reverb."),
    ],
    groups=[
        ("BOW", [
            ("BOW", "CELLO / VIOLA / BASS", "CELLO", "Character of the swell and bow noise."),
            ("TRIGGER", "EVERY / GAP", "EVERY", "Swell every note, or only after a gap. SENS sets detection."),
            ("SWELL MS", "20-4000 ms", "600", "Swell time."),
            ("PRESSURE", "0-100%", "50", "Bow pressure: more sustain, a bowed buzz and a brighter tone."),
            ("GRIT", "0-100%", "50", "Rosin scratch, pitched by the note's own waveform so it follows what you play. Finely graded: low settings are a faint grain, 100 is a strong scrape."),
            ("BLOOM", "0-100%", "45", "Reverb behind the bow. It is added at the very end of the chain, so FADE and DiSiNTEGRATE never process it."),
            ("MIX", "0-100%", "100", "Card mix."),
        ]),
        ("FADE", [
            ("TAPE", "CASSETTE / REEL / VHS", "CASSETTE", "Kind of wear."),
            ("AGE BY", "NOTE / PHRASE / BAR", "NOTE", "What resets the clock."),
            ("AGE MS", "100-9999 ms", "3000", "How long until fully aged."),
            ("WARBLE", "0-100%", "40", "Worn-tape drift: the pitch wanders to random places at uneven times, plus flutter. Eased in, so new notes start steady."),
            ("DULL", "0-100%", "45", "Treble loss."),
            ("HISS", "0-100%", "25", "Gated tape hiss."),
            ("WEAR", "0-100%", "15", "Saturation and dropouts."),
            ("MIX", "0-100%", "100", "Card mix."),
        ]),
        ("DiSiNTEGRATE", [
            ("CHORUS", "CLASSIC / LUSH / BASS", "CLASSIC", "Chorus voicing."),
            ("MELT BY", "NOTE / PHRASE / BAR", "NOTE", "What resets the melt."),
            ("RATE / DEPTH", "0-100%", "30 / 50", "Chorus speed and depth."),
            ("MELT MS", "100-9999 ms", "2500", "Time until the chorus melts into a wash."),
            ("WASH", "0-100%", "60", "How much melts. As it melts the chorus also smears, blurring into the wash rather than just fading into it."),
            ("LOW HZ", "20-400 Hz", "120", "Below this stays centred and dry."),
            ("MIX", "0-100%", "100", "Card mix."),
        ]),
    ],
    tips=["BOW alone on clean guitar is an instant volume-pedal swell.", "FADE by PHRASE makes the end of every line sound like an old memory."],
    specs=[("Type", "Audio effect (AU aufx), VST3, Standalone"), ("Latency", "About 22 ms (reported)"), ("Output", "Stereo")],
),
# ---------------------------------------------------------------------------
dict(
    slug="info", name="iNFO", accent="#F6AE28", kind="fx", motion="info",
    what="AUDIO ANALYSER",
    tagline="Tells you the key, chord, note, tuning, tempo and loudness of whatever is playing, live.",
    intro=[
        "iNFO listens and tells you what it hears. Put it on any track or the master and it shows the key, the "
        "chord, the single note being played (and how far it is from in tune), the tempo, the tuning of the whole "
        "recording, and its loudness. It also writes out the chord sequence as the song plays.",
        "Your audio passes through untouched. The listening happens on a separate thread, so it costs almost "
        "nothing in the audio path.",
    ],
    images=[("info_song.webp", "A song playing: key, chord, tempo, tuning, loudness and the chord sequence so far."),
            ("info_note.webp", "A single note: its name and how many cents it is off."),
            ("info_min.webp", "MIN keeps the top row of readouts and the shape.")],
    quick=[
        "Insert iNFO on a track or bus and press play.",
        "Read the KEY, CHORD, NOTE and TEMPO wells at the top.",
        "Watch the CHORD SEQUENCE fill in. Press RESET to start again at a new section.",
        "Press COPY to put everything on the clipboard as plain text.",
    ],
    how=[
        ("One note or a chord", "A clear single pitch shows in NOTE with its cents; several notes show as a CHORD. A note's own overtones are not mistaken for a chord."),
        ("Tuning", "TUNING HZ is where the recording's A sits (for example 443 Hz), and the small number is how many cents that is from REF HZ."),
        ("Tempo", "Read from the rhythm of the audio, not from the host. BPM RANGE picks the octave, so a song at 70 or 140 has one answer."),
        ("Loudness", "LOUDNESS LUFS is the integrated loudness since the last reset; LAST 3 SEC LUFS is the short-term level; PEAK DB the highest sample."),
        ("The shape", "Twelve corners, a fifth apart. A corner reaches out as its note sounds; grey marks outside show the key's scale; accent marks show the chord, with a diamond on the root. It tilts with the tuning and jumps on each hit."),
    ],
    groups=[
        ("READOUTS", [
            ("KEY", "-", "-", "The key of the music so far."),
            ("CHORD", "-", "-", "The chord sounding now."),
            ("NOTE", "-", "-", "A single note and its cents against REF HZ."),
            ("TEMPO BPM", "-", "-", "The tempo heard in the audio."),
            ("TUNING HZ", "-", "-", "Where A4 sits in the recording."),
            ("LOUDNESS LUFS / LAST 3 SEC LUFS / PEAK DB", "-", "-", "Integrated loudness, short-term loudness and sample peak."),
            ("CHORD SEQUENCE", "-", "-", "Every chord change heard since the last reset."),
        ]),
        ("SETTINGS", [
            ("NOTE NAMES", "AUTO / SHARP / FLAT", "AUTO", "AUTO spells notes to suit the key."),
            ("CHORDS", "SIMPLE / FULL", "FULL", "SIMPLE: major and minor only. FULL adds 5, dim, aug, sus2, sus4, 7, maj7 and min7."),
            ("BPM RANGE", "60-120 / 80-160 / 100-200", "80-160", "The tempo octave to report in."),
            ("RESET", "-", "-", "Clears the key, sequence and loudness and starts listening again."),
            ("COPY", "-", "-", "Copies all the readouts as text."),
            ("REF HZ", "400-480 Hz", "440", "Your reference A for NOTE and TUNING."),
            ("GATE DB", "-80 to -20 dB", "-50", "Below this level iNFO stops listening, so tails and noise don't count."),
            ("STEADY MS", "50-999 ms", "300", "How long a chord must hold before it is added to the sequence."),
            ("ON", "ON / OFF", "ON", "Off holds the readouts where they are."),
        ]),
    ],
    tips=["Put it on a reference track to find its key and tempo before you start writing.",
          "Raise STEADY MS on busy, strummed parts so passing chords don't clutter the sequence.",
          "If a sample sounds slightly out with your synths, TUNING HZ tells you how far to retune."],
    specs=[("Type", "Audio effect (AU aufx), VST3, Standalone"), ("Audio", "Passes through untouched"), ("Latency", "None")],
),
# ---------------------------------------------------------------------------
dict(
    slug="relic", name="RELiC", accent="#519E8A", kind="fx", motion="relic",
    what="DECAYING TAPE LOOP",
    tagline="Capture a loop and listen to it wear away over minutes, flake by flake, into a reverb.",
    intro=[
        "RELiC plays your audio from a loop of old tape whose coating crumbles each time it passes the head. "
        "Small holes appear, grow and join, the sound dulls and wobbles, and over minutes the loop turns into a "
        "fragile husk of fragments. A reverb behind it smooths the ruins into a wash.",
        "In LOOP mode you capture a few bars and listen to them decay. In LIVE mode your playing runs through a "
        "worn loop that keeps on decaying, with ECHO leaving earlier passes on the tape.",
    ],
    images=[("relic_wearing.webp", "The loop as a block of tape: squares are fresh, diamonds worn, dots nearly gone."),
            ("relic_transients.webp", "TRANSIENTS on: the hits (triangles) hold on longest."),
            ("relic_motion.webp", "A cell's life, from fresh coating to gone."),
            ("relic_live.webp", "LIVE mode."), ("relic_spring.webp", "SPRING on, with its TONE switch."),
            ("relic_mod.webp", "MOD open along the bottom: the seven sources, the LFO's settings, and the knobs it moves.")],
    quick=[
        "Insert RELiC on a track, bus or send.",
        "In LOOP mode set BARS and press CAPTURE. With the host playing it starts on the next bar line.",
        "Let it play. EROSION sets how fast it wears; at the default 35 a 4-bar loop is a husk in about four and a half minutes.",
        "Press RESTORE TAPE for fresh coating, or CAPTURE again for new audio.",
    ],
    how=[
        ("Damage that stays put", "Holes never heal and never move, so each pass sounds like the last one with a little more missing."),
        ("Holes spread", "CLUSTER makes damage grow from existing holes, as real tape crumbles at its edges. At 0 it wears in scattered pinholes."),
        ("A husk, not silence", "About a third of the tape keeps a scrap of coating, so the end is a quiet ghost of the loop."),
        ("TRANSIENTS", "Hits wear at under a third of the rate and holes don't spread into them, so drums and plucks are the last thing to go."),
        ("No clicks", "The loop seam, every hole, re-captures and restores all fade."),
    ],
    groups=[
        ("TAPE", [
            ("MODE", "LOOP / LIVE", "LOOP", "Capture a loop and let it decay, or run your playing through a decaying loop."),
            ("TRANSIENTS", "ON / OFF", "OFF", "Keeps hits longest."),
            ("BARS", "1-16 bars", "4", "Loop length."),
            ("EROSION", "0-100%", "35", "How fast the coating wears. 0 freezes the damage where it is."),
            ("CLUSTER", "0-100%", "60", "How much damage spreads from existing holes."),
            ("WEAR", "0-100%", "60", "How dull worn tape gets before it drops out. Damaged tape also dips in level now and then; fresh tape never does."),
            ("WOW", "0-100%", "25", "Worn-tape drift: the pitch wanders to random places every 80-220 ms, up to about 40 cents on ruined tape. Deeper as the tape decays."),
            ("HISS", "0-100%", "20", "Tape hiss and crackle at the flake edges."),
            ("ECHO", "0-100%", "50", "LIVE only: how much of each earlier pass stays on the tape."),
            ("CAPTURE", "-", "-", "Records BARS bars into the loop."),
            ("RESTORE TAPE", "-", "-", "Fresh coating on the same audio."),
        ]),
        ("REVERB", [
            ("SPRING", "ON / OFF", "OFF", "Swaps the hall for the BB DSP measured spring (crossfaded, so it never clicks)."),
            ("TONE", "BRIGHT / DARK", "BRIGHT", "Shown only while SPRING is on."),
            ("SPACE", "0-100%", "45", "Size of the reverb (hall or spring)."),
            ("DECAY S", "0.5-20 s", "6", "Reverb length."),
            ("MIX", "0-100%", "50", "Dry against tape and reverb."),
        ]),
    ],
    tips=["THE LONG HOUR preset on a held synth chord is a slow, evolving ambient piece.",
          "LIVE mode with 1 bar and high ECHO is a broken tape delay.", "The RUSTY SPRING preset puts the decaying loop through a dark, dripping spring.",
          "Try TRANSIENTS on a drum loop: the cymbals and tails flake away and the hits remain.",
          "The captured loop is not yet saved with the session, so bounce anything you want to keep."],
    specs=[("Type", "Audio effect (AU aufx), VST3, Standalone"), ("Loop", "1-16 bars"), ("Output", "Stereo")],
),
# ---------------------------------------------------------------------------
dict(
    slug="silk", name="SiLK", accent="#B07BAC", kind="fx", motion="silk",
    what="RESONANCE SMOOTHER",
    tagline="Finds harsh peaks and whistles as they happen and turns down only those frequencies.",
    intro=[
        "SiLK is a dynamic resonance smoother. Many times a second it looks at the whole spectrum, finds the "
        "frequencies that poke out above their neighbours (whistles, harsh vocal peaks, boxy room tones, ringing "
        "guitar notes) and pulls just those down, only while they are there.",
        "Unlike an EQ it moves with the music: a note that rings out is tamed, and the same frequency is left "
        "alone the moment it stops being a problem.",
    ],
    images=[("silk_mod.webp", "The full panel with MOD open. The square is your sound; lilac tips are what SiLK is shaving off right now."),
            ("silk_states.webp", "The square at rest, at more depth, in HARD mode, with DELTA, and bypassed.")],
    quick=[
        "Insert SiLK on a vocal, guitar, bus or anything that sounds harsh.",
        "Start from a preset such as DE-HARSH VOCAL or TAME GUITAR.",
        "Raise DEPTH until the harshness goes, then back off a little.",
        "Switch DELTA on to hear only what is being removed.",
    ],
    how=[
        ("Peaks against their neighbours", "Each frequency is compared with the level around it. SELECTIVITY sets how wide that neighbourhood is: low settings catch broad build-ups, high settings only narrow whistles."),
        ("Only when needed", "ATTACK and RELEASE set how fast a cut arrives and lets go, so SiLK follows the music rather than holding a fixed EQ."),
        ("Reading the shape", "Pitch runs round the square's edge, lows at the bottom-left, highs along the bottom. Anything that sticks out bristles into a spike, and the lilac tips are being cut. The more SiLK takes off, the rounder the corners get."),
        ("Latency", "SiLK looks at the sound in short slices, which delays it by 1024, 2048 or 4096 samples depending on RESOLUTION. It reports this so your DAW lines everything up."),
    ],
    groups=[
        ("MAIN", [
            ("MODE", "SOFT / HARD", "SOFT", "SOFT cuts gently; HARD pulls peaks down further."),
            ("RESOLUTION", "LOW / MID / HIGH", "MID", "Frequency detail. HIGH is finer but slower to react and adds more latency."),
            ("DELTA", "ON / OFF", "OFF", "Plays only what is being removed."),
            ("DEPTH", "0-100%", "50", "How far peaks are pulled down (up to 24 dB)."),
            ("SELECTIVITY", "0-100%", "50", "From broad build-ups (2 octaves) to only sharp peaks (1/6 octave)."),
            ("SHARPNESS", "0-100%", "50", "From wide, gentle cuts to narrow, surgical ones."),
            ("ATTACK MS", "0.5-50 ms", "5", "How fast a cut arrives."),
            ("RELEASE MS", "10-500 ms", "80", "How fast it lets go."),
            ("LINK", "0-100%", "100", "Stereo link: 0 treats left and right on their own; 100 gives both sides the deeper cut."),
            ("MIX", "0-100%", "100", "Dry against smoothed."),
            ("TRIM DB", "-12 to +12 dB", "0", "Output level."),
        ]),
    ],
    tips=["KILL THE WHISTLE (HARD, high selectivity and sharpness) removes feedback-like rings and nothing else.",
          "On a mix bus use low DEPTH and SELECTIVITY with a slow RELEASE for gentle glue.",
          "Use DELTA while setting SELECTIVITY: you should hear only the harsh part, not the body of the sound."],
    specs=[("Type", "Audio effect (AU aufx), VST3, Standalone"), ("Latency", "1024 / 2048 / 4096 samples"), ("Output", "Mono or stereo")],
),

# ---------------------------------------------------------------------------
dict(
    slug="wilt", name="WiLT", accent="#F28583", kind="fx", motion="wilt",
    what="GRANULAR NOTE LIFE",
    tagline="Hear a granular life cycle of your notes: they bloom with colour, wilt as pitch and tone droop, then drop and drift away on the wind.",
    intro=[
        "WiLT gives each note a life. As soon as you play, BLOSSOM opens a cloud of grains out of the note. As "
        "the note rings on, DROOP bends its pitch down, darkens it and lets it sag. Near the end, PETAL sheds "
        "small falling grains that drift out across the stereo field.",
        "All three cards share one LIFE clock, so the whole flower ages together. Play short notes and they "
        "stay fresh buds; hold them and they wilt.",
    ],
    images=[("wilt_default.webp", "BLOSSOM, DROOP and PETAL: a flower opening, a stem bending, petals falling."),
            ("wilt_autumn.webp", "The AUTUMN preset late in a note's life."),
            ("wilt_fresh.webp", "A fresh note: every card a closed bud."),
            ("wilt_all_minimized.webp", "All three cards minimised to their animations."),
            ("wilt_mod.webp", "MOD open along the bottom: the seven sources, the LFO's settings, and the knobs it moves.")],
    quick=["Insert WiLT on guitar, keys, vocals or synths.", "Set LIFE in the header: how long a note takes to live its whole life.", "Hold a note and watch it bloom, droop and shed.", "Pick a preset such as TIME-LAPSE or PRESSED FLOWER, or switch cards on one at a time."],
    how=[
        ("One life for all three", "LIFE counts each note's age, and every card responds to the same clock. SEASON sets what resets it: each NOTE, each PHRASE, or each BAR (from the host's position)."),
        ("Fresh after a rest", "When the sound dies away the clock goes back to zero, so a note after a pause always starts as a bud."),
        ("Hears every new note", "New-note ears listen for every new note (a fresh attack, a new pitch played legato, a quieter note after a loud one) and restart the clock right on its attack. WiLT runs 10 ms behind to do this, and reports it so your DAW lines everything up."),
    ],
    groups=[
        ("HEADER", [
            ("SEASON", "NOTE / PHRASE / BAR", "NOTE", "What starts a new life."),
            ("LIFE MS", "200-9999 ms", "4000", "How long a whole life lasts."),
            ("OUTPUT DB", "-24 to +12 dB", "0", "Final level."),
        ]),
        ("BLOSSOM", [
            ("VARIETY", "UNISON / OCTAVE / FIFTH / WILD", "OCTAVE", "The pitches the bloom opens into."),
            ("BLOOM", "0-100%", "60", "How far the flower opens."),
            ("GRAIN MS", "10-400 ms", "120", "Grain length."),
            ("DENSITY", "0-100%", "50", "How many grains."),
            ("SCATTER", "0-100%", "40", "How far back in the note grains reach."),
            ("SPREAD", "0-100%", "60", "Stereo width of the cloud."),
            ("MIX", "0-100%", "100", "Card mix."),
        ]),
        ("DROOP", [
            ("CURVE", "GENTLE / STEADY / SUDDEN", "GENTLE", "How the droop arrives."),
            ("BENDS", "PITCH + TONE / PITCH / TONE", "PITCH + TONE", "What droops."),
            ("SAG CT", "0-1200 cents", "200", "How far the pitch falls by the end of LIFE."),
            ("ONSET", "0-100%", "30", "How much of LIFE passes before it starts to droop."),
            ("WITHER", "0-100%", "50", "How far the tone darkens."),
            ("WOBBLE", "0-100%", "25", "The stem swaying as it bends."),
            ("LEVEL", "0-100%", "30", "How much the note's level wilts."),
            ("MIX", "0-100%", "100", "Card mix."),
        ]),
        ("PETAL", [
            ("WIND", "STILL / BREEZE / GUST", "BREEZE", "How the petals blow."),
            ("TONE", "SOFT / BRIGHT / DARK", "SOFT", "Colour of the petals."),
            ("PETALS", "0-100%", "50", "How many fall."),
            ("FALL CT", "0-1200 cents", "500", "How far each one drops in pitch as it falls."),
            ("DRIFT", "0-100%", "70", "How far out across the stereo field they go."),
            ("LENGTH MS", "50-2000 ms", "600", "How long each petal takes to fall."),
            ("SHED", "0-100%", "50", "How much of LIFE passes before they start to fall."),
            ("MIX", "0-100%", "100", "Card mix."),
        ]),
    ],
    tips=["DROOP alone with SAG 1200 and a SUDDEN curve is a tape-stop on every held note.",
          "SEASON BAR makes the whole band bloom and wilt in time with the bars (try A BLOOM A BAR).",
          "DANDELION (BLOSSOM only, WILD variety) turns a single note into a shimmering cloud."],
    specs=[("Type", "Audio effect (AU aufx), VST3, Standalone"), ("Latency", "About 10 ms (reported)"), ("Output", "Stereo")],
),
# ---------------------------------------------------------------------------
dict(
    slug="mirage", name="MiRAGE", accent="#F26419", kind="fx", motion="mirage",
    what="HELD-NOTE SHIMMER",
    tagline="Shimmer, blur and turn up the heat on long held notes.",
    intro=[
        "MiRAGE leaves short notes alone. Hold a note past the HORIZON and it starts to heat up: SHIMMER lifts a "
        "halo an octave or a fifth above it, HAZE blurs its detail like hot air, and WAVER makes its pitch swim.",
        "All three cards follow one shared heat, so a long note slowly turns into a mirage of itself while quick "
        "playing stays clear and dry.",
    ],
    images=[("mirage_default.webp", "SHIMMER, HAZE and WAVER: rising sparks, a hazy sun and wavering lines."),
            ("mirage_oasis.webp", "The OASIS preset."),
            ("mirage_fresh.webp", "A fresh note: cold and clear."),
            ("mirage_all_minimized.webp", "All three cards minimised."),
            ("mirage_mod.webp", "MOD open along the bottom: the seven sources, the LFO's settings, and the knobs it moves.")],
    quick=["Insert MiRAGE on a lead, pad, vocal or guitar.", "Play short notes: nothing happens. Hold a long one: it heats up.", "Set HORIZON for how long a note must ring first, and RISE for how quickly it heats.", "Try DESERT ROAD or LONG EXPOSURE."],
    how=[
        ("Heat", "Heat is how far a note has rung past HORIZON, rising to full over RISE. HEAT BY sets what starts a fresh, cold note: each NOTE, each PHRASE or each BAR."),
        ("Fresh every note", "The heat restarts at every new note, not just after a silence: new-note ears listen for every new note (a fresh attack, a new pitch played legato, a quieter note after a loud one) and restart the clock right on its attack. MiRAGE runs 10 ms behind to do this, and reports it so your DAW lines everything up."),
        ("Low end stays put", "WAVER keeps everything below LOW HZ steady and centred."),
    ],
    groups=[
        ("HEADER", [
            ("HEAT BY", "NOTE / PHRASE / BAR", "NOTE", "What resets the heat."),
            ("HORIZON MS", "0-4000 ms", "700", "How long a note must ring before it heats."),
            ("RISE MS", "50-9999 ms", "1500", "How long it takes to reach full heat."),
            ("OUTPUT DB", "-24 to +12 dB", "0", "Final level."),
        ]),
        ("SHIMMER", [
            ("INTERVAL", "OCTAVE / FIFTH / OCT + FIFTH / TWO OCTAVES", "OCTAVE", "The halo's pitch above the note."),
            ("AMOUNT", "0-100%", "50", "Halo level at full heat."),
            ("ABOVE HZ", "100-4000 Hz", "600", "Only what's above this feeds the shimmer, so low notes stay clean."),
            ("DECAY", "0-100%", "50", "How long the halo rings on."),
            ("SPARKLE", "0-100%", "40", "Movement in the halo."),
            ("WIDTH", "0-100%", "80", "Stereo width."),
            ("MIX", "0-100%", "100", "Card mix."),
        ]),
        ("HAZE", [
            ("TEXTURE", "MIST / STEAM / DUST", "MIST", "The kind of blur."),
            ("SMEAR", "0-100%", "50", "How far detail is blurred in time."),
            ("DRIFT", "0-100%", "40", "How much the blur moves."),
            ("SOFTEN", "0-100%", "30", "Top end lost."),
            ("TAIL", "0-100%", "30", "How long the haze hangs on."),
            ("WIDTH", "0-100%", "70", "Stereo width."),
            ("MIX", "0-100%", "100", "Card mix."),
        ]),
        ("WAVER", [
            ("SHAPE", "RIPPLE / SHIVER / SWELL", "RIPPLE", "How the pitch moves."),
            ("DEPTH CT", "0-50 cents", "15", "Pitch swing at full heat."),
            ("RATE", "0-100%", "40", "From about 0.2 Hz to 9 Hz."),
            ("REACT", "0-100%", "50", "How much harder it ripples the louder you play."),
            ("WIDTH", "0-100%", "80", "The two sides swing apart."),
            ("LOW HZ", "20-400 Hz", "120", "Below this stays steady and centred."),
            ("MIX", "0-100%", "100", "Card mix."),
        ]),
    ],
    tips=["HALO (SHIMMER only) turns held vocal notes into a glassy octave choir.",
          "A short HORIZON with a fast RISE (try FEVER) makes even quick phrases shiver.",
          "HEAT BY BAR lets each bar of a pad heat up and reset in time with the song."],
    specs=[("Type", "Audio effect (AU aufx), VST3, Standalone"), ("Latency", "About 17 ms (reported)"), ("Output", "Stereo")],
),
# ---------------------------------------------------------------------------
dict(
    slug="cinder", name="CiNDER", accent="#E4572E", kind="fx", motion="cinder",
    what="DYNAMIC SATURATION",
    tagline="Dynamic saturation that heats up the more fuel you give it: hear it crackle the harder you hit, and lose its fidelity as it turns to ash.",
    intro=[
        "CiNDER keeps a fire going under your sound. Playing stokes it, hard attacks throw fuel on at once, and "
        "when you ease off it slowly cools. Three cards follow that one fire.",
        "SPARK crackles on hard attacks. GLOW saturates the sound, getting hotter rather than louder as the fire "
        "builds. ASH turns the tail to grit and grain as the fire dies down.",
    ],
    images=[("cinder_default.webp", "SPARK, GLOW and ASH: a spark on its track, a glowing coal, a block of ash."),
            ("cinder_campfire.webp", "The CAMPFIRE preset."),
            ("cinder_attack.webp", "A hard attack: sparks fly and the coal flares."),
            ("cinder_cooling.webp", "Cooling: the coal dims and the ash crumbles."),
            ("cinder_mod.webp", "MOD open along the bottom: the seven sources, the LFO's settings, and the knobs it moves.")],
    quick=["Insert CiNDER on drums, bass, guitar or a bus.", "Play: dig in harder to stoke the fire.", "Set STOKE for how readily playing builds the fire and COOL for how slowly it dies.", "Try CAMPFIRE, BLOWTORCH or LAST LIGHT."],
    how=[
        ("One fire", "The fire runs from cold to roaring. It catches in 2 s at STOKE 0 and 0.2 s at 100, and cools over COOL. Every card reads the same fire."),
        ("Hotter, not louder", "GLOW adds drive as the fire builds but holds the level, so it thickens instead of jumping out."),
        ("No latency", "CiNDER works without lookahead."),
    ],
    groups=[
        ("HEADER", [
            ("STOKE", "0-100%", "50", "How fast playing builds the fire."),
            ("COOL MS", "100-9999 ms", "1500", "How long the fire takes to cool."),
            ("OUTPUT DB", "-24 to +12 dB", "0", "Final level."),
        ]),
        ("SPARK", [
            ("WOOD", "PINE / OAK / BIRCH", "OAK", "Character of the crackle."),
            ("CRACKLE", "0-100%", "50", "How much crackle."),
            ("BURST MS", "20-1000 ms", "250", "How long a hard attack crackles for."),
            ("TONE HZ", "300-8000 Hz", "2500", "Pitch of the sparks."),
            ("THRESHOLD", "0-100%", "50", "How hard you have to play to strike sparks."),
            ("WIDTH", "0-100%", "70", "Stereo spread of the sparks."),
            ("MIX", "0-100%", "100", "Card mix."),
        ]),
        ("GLOW", [
            ("FLAME", "CANDLE / HEARTH / FORGE", "HEARTH", "From gentle to fierce saturation."),
            ("DRIVE", "0-100%", "50", "How hard it drives at full heat."),
            ("WARMTH", "0-100%", "50", "Low end up and top end rounded off as it heats."),
            ("BIAS", "0-100%", "30", "Even harmonics."),
            ("SAG", "0-100%", "30", "Squashes as it heats."),
            ("TRIM DB", "-12 to +12 dB", "0", "Card level."),
            ("MIX", "0-100%", "100", "Card mix."),
        ]),
        ("ASH", [
            ("TEXTURE", "SOOT / CINDERS / DUST", "SOOT", "The kind of grit."),
            ("ASH", "0-100%", "60", "How much of the cooling turns to ash."),
            ("CRUSH", "0-100%", "50", "How coarse it gets."),
            ("CRUMBLE", "0-100%", "30", "Crackly grit under the tail."),
            ("DARKEN", "0-100%", "40", "Top end lost."),
            ("SETTLE", "0-100%", "50", "How soon in the cooling the ash shows."),
            ("MIX", "0-100%", "100", "Card mix."),
        ]),
    ],
    tips=["On a drum bus, SPARK with a high THRESHOLD crackles only on the snare and kick.",
          "VALVE WARMTH (GLOW only) is a gentle saturator that warms up as a song builds.",
          "ASH with a long COOL turns reverb tails and sustained chords into crumbling lo-fi."],
    specs=[("Type", "Audio effect (AU aufx), VST3, Standalone"), ("Latency", "None"), ("Output", "Stereo")],
),

# ---------------------------------------------------------------------------
dict(
    slug="flicker", name="FLiCKER", accent="#F26419", kind="mfx", motion="flicker",
    what="STUTTER, GATE + THROWS",
    tagline="Beat repeats, rhythmic gate and pump, and delay or reverb throws, ridden from the mod wheel.",
    intro=[
        "FLiCKER puts the classic stutter-house moves side by side. STUTTER repeats a slice of the beat, GATE + "
        "PUMP chops and ducks the sound in rhythm, and THROW sends bits of it into a delay or reverb that rings out.",
        "The MOD section ties them to your mod wheel: the wheel plays MACRO 1, and MACRO 1 can move any number of "
        "knobs at once. One push can raise the stutter chance, speed up the repeats, tighten the gate and open the "
        "throw. The knobs themselves never move, so letting go of the wheel puts everything back. The LFO, a drawn "
        "ENV and a EUCLID rhythm can move knobs too, hands-free.",
    ],
    images=[("flicker_mod.webp", "STUTTER, GATE + PUMP and THROW on top, the MOD section below: MACRO 1 (the mod wheel) and every knob it moves."),
            ("flicker_minimised.webp", "Every card minimised.")],
    quick=[
        "In Logic, insert FLiCKER on an audio track (AU MIDI-controlled Effects), and pick the MIDI track with your keyboard in the plug-in header's Side Chain menu so it gets the mod wheel.",
        "Pick a preset such as VOCAL CHOP, BUILD ROLL or PUMP HOUSE.",
        "Push the mod wheel up and down. The rings inside the knobs show each one moving; MACRO 1 in the MOD section lists them all.",
        "Turn the MIDI switch on if you want notes to start the effect and play it only while held.",
    ],
    how=[
        ("Locked to the beat", "Stutters, gates, pumps, throws and the MOD sources all follow the host's tempo and bar position, with 22 rates from 2 bars to 1/128 (dotted and triplet included)."),
        ("The mod wheel is MACRO 1", "The wheel (CC 1) takes MACRO 1 over at once and the MACRO 1 knob follows it, so the host can record it. Drag MACRO 1 (or any MOD source) onto a knob to choose what the wheel moves, and set how far in its list."),
        ("Rates keep their kind", "STUTTER RATE, STEP, PUMP RATE and TIME are knobs that step through the rates. Moved by MOD, a dotted rate stays dotted and a triplet stays a triplet."),
        ("MIDI mode", "With MIDI on, each note restarts everything from its downbeat and the effect plays only while the note is held. In between you hear the dry sound, and throw tails ring on."),
    ],
    groups=[
        ("STUTTER", [
            ("RATE", "2/1 to 1/128", "1/16", "Length of the repeated slice."),
            ("EVERY", "1/4 BEAT to 4 BARS", "1 BAR", "How often a stutter may happen."),
            ("PLACE", "START / END", "END", "At the start or the end of each EVERY."),
            ("CHANCE", "0-100%", "50", "How likely each stutter is."),
            ("HOLD", "5-100%", "25", "How much of EVERY the stutter lasts."),
            ("RAMP", "-100 to +100%", "0", "Repeats speed up or slow down as they go."),
            ("PITCH", "-24 to +24 st", "0", "Repeats bend up or down in pitch."),
            ("DECAY", "0-100%", "0", "Repeats fade away."),
            ("MIX", "0-100%", "100", "Card mix."),
        ]),
        ("GATE + PUMP", [
            ("PATTERN", "STRAIGHT / EIGHTHS / OFFBEAT / SKIP / CHOP 3-3-2 / CHOP RUSH / TRESILLO / ROLL / BROKEN / RANDOM", "CHOP 3-3-2", "The gate's rhythm."),
            ("STEP", "2/1 to 1/128", "1/16", "Gate step length."),
            ("PUMP RATE", "2/1 to 1/128", "1/4", "How often the pump ducks."),
            ("DEPTH", "0-100%", "80", "How far the gate closes."),
            ("LENGTH", "10-100%", "70", "How much of each step stays open."),
            ("SMOOTH MS", "1-20 ms", "3", "Gate edge softness."),
            ("SWING", "0-100%", "0", "Swings the gate."),
            ("PUMP", "0-100%", "40", "Pump depth."),
            ("RELEASE", "10-100%", "60", "How long the pump takes to come back."),
            ("DUCK / GATE", "switch", "DUCK", "DUCK swells back like sidechain compression; GATE snaps back."),
        ]),
        ("THROW", [
            ("TYPE", "DELAY / PING-PONG / REVERB / BOTH", "BOTH", "What the sound is thrown into."),
            ("TIME", "2/1 to 1/128", "1/8D", "Delay time."),
            ("SOURCE", "ALL / PRE GATE / REPEATS", "REPEATS", "What gets thrown: everything, the sound before the gate, or only the stutter repeats."),
            ("SEND", "0-100%", "60", "How much is thrown."),
            ("FEEDBACK", "0-95%", "45", "Delay repeats."),
            ("SIZE", "0-100%", "60", "Reverb size."),
            ("TONE", "-100 to +100%", "0", "Darker or brighter throws."),
            ("DUCK", "0-100%", "40", "Pushes the throws down while the dry sound plays."),
            ("LEVEL", "0-100%", "70", "Throw level."),
        ]),
        ("HEADER", [
            ("MIDI", "ON / OFF", "OFF", "Notes start the effect and play it while held."),
            ("MOD", "ON / OFF", "ON", "Shows the MOD section along the bottom; see Getting Started for how MOD works. MACRO 1 is the mod wheel."),
            ("OUTPUT DB", "-24 to +12 dB", "0", "Final level."),
        ]),
    ],
    tips=["BUILD ROLL with the wheel pushed slowly up over 8 bars is an instant pre-drop riser.",
          "Set SOURCE to REPEATS so only the stutters get thrown into the delay: the groove stays dry.",
          "AUTO PUMP builds the pump by itself with ENV over 4 bars and swells the throws with the LFO; the wheel deepens the gate.",
          "Turn MIDI on and play short notes on the beat for stutters exactly where you want them."],
    specs=[("Type", "MIDI-controlled effect (AU aumf), VST3, Standalone"), ("Input", "Audio; MIDI for the mod wheel and notes"), ("Output", "Stereo")],
),

# ---------------------------------------------------------------------------
dict(
    slug="wabi-sabi", name="WABi-SABi", accent="#F6AE28", kind="inst", motion="wabi", dark=True,
    what="AMBIENT DRONE INSTRUMENT",
    tagline="Soft drones that age the longer you hold them, now and then break, and are mended with gold tones.",
    intro=[
        "WABi-SABi is an ambient instrument built on imperfection. Each key plays a slow, breathing drone made of a "
        "few strands that drift gently out of tune with each other. Hold a note and it ages: it darkens, wobbles "
        "like worn tape and gathers dust.",
        "Now and then a sounding note breaks: it sinks into a short, smooth gap, and a soft gold tone fades into "
        "the gap at a consonant interval, like the gold seams of a mended bowl. Play harder or hold longer and "
        "notes break more often.",
    ],
    images=[("wabi_held.webp", "MATERiAL, PATiNA and KiNTSUGi: a breathing form, the same form slumped with age and dust, and gold seams where notes broke."),
            ("wabi_default.webp", "At rest."),
            ("wabi-sabi_mod.webp", "The MOD section open below the cards.")],
    quick=["Load WABi-SABi as a software instrument.", "Hold a chord and wait: the drone blooms in over BLOOM ms.", "Keep holding: it darkens and wobbles with age, and now and then a note breaks and is mended with gold.", "Try MORNING TEA, GOLDEN REPAIR or LONG EXHALE."],
    how=[
        ("Three cards", "MATERiAL is the sound itself, PATiNA is how it ages, and KiNTSUGi is how it breaks and is mended. SPACE in the header sends it all into a hall."),
        ("Keys can remember", "With PATiNA's MEMORY on, a key keeps half the age it reached, so the keys you play most sound the most worn. The wear is saved with the project; RESTORE clears it."),
        ("Room to breathe", "MA lets the whole drone recede for a few seconds now and then, leaving space for the gold tones and the reverb."),
    ],
    groups=[
        ("MATERiAL", [
            ("MATERIAL", "BREATH / REED / PAPER / FELT / GLASS", "BREATH", "The kind of drone."),
            ("BLOOM MS", "10-20000 ms", "2500", "How slowly a note swells in."),
            ("FADE MS", "100-30000 ms", "6000", "How long it takes to fade after you let go."),
            ("TONE", "0-100%", "45", "Brightness."),
            ("FLAW", "0-100%", "35", "How far the strands drift out of tune with each other. 0 is perfectly in tune."),
            ("AIR", "0-100%", "35", "Breath noise, tuned to the note."),
            ("WIDTH", "0-100%", "70", "Stereo width."),
        ]),
        ("PATiNA", [
            ("MEMORY", "OFF / LIVE / ALWAYS", "OFF", "Whether keys remember their age. LIVE only remembers while the transport is stopped or recording."),
            ("RESTORE", "-", "-", "Clears every key's remembered wear."),
            ("AGE S", "5-300 s", "40", "How long a held note takes to age fully."),
            ("DARKEN", "0-100%", "50", "How dark an old note gets."),
            ("WOBBLE", "0-100%", "30", "Worn-tape pitch and level wobble as it ages."),
            ("DUST", "0-100%", "25", "Dusty crackle that gathers on old notes."),
        ]),
        ("KiNTSUGi", [
            ("SEAMS", "OCTAVES / FIFTHS / OPEN", "FIFTHS", "The intervals the gold tones use."),
            ("BREAK", "0-100%", "30", "How often notes break. Harder-played and older notes break more."),
            ("GOLD", "0-100%", "60", "Level of the gold tones."),
            ("RING MS", "500-12000 ms", "4000", "How long a gold tone rings into the space."),
            ("SHIMMER", "0-100%", "30", "A gentle beating in the gold."),
            ("MA", "0-100%", "0", "How often the drone steps back to leave silence."),
        ]),
        ("HEADER", [
            ("SPACE", "0-100%", "50", "Hall reverb; the gold sits deeper in it."),
            ("OUTPUT DB", "-24 to +12 dB", "0", "Final level."),
        ]),
    ],
    tips=["BREAK 0 gives a pure, slowly ageing pad with no gaps.",
          "MEMORY ALWAYS on a piece you return to lets the instrument wear in over days.",
          "GLASS with SEAMS OCTAVES and a long RING is the most bell-like; FELT is the softest."],
    specs=[("Type", "Instrument (AU aumu), VST3, Standalone"), ("Input", "MIDI"), ("Output", "Stereo")],
),

]
