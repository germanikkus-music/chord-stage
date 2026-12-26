# Chord Stage

A live-performance chord helper for the AKAI MPK mini Plus II (works with any MIDI keyboard). One web page, no install.

- Pick a key and scale; wrong notes are corrected to the nearest note in the key.
- Optional bass keys on the far left for the piano left hand (single notes, octaves or root + 5th), kept in key. A bass-guitar sound on MIDI channel 2 is also available.
- Keys below the split play one-finger chords; keys above play melody.
- Pads 1–7 play the chords of the key. With a progression loaded, pad 8 plays the next chord.
- Type a progression per song (`Imaj7 vi7 ii7 V7`, `G D Em C`, `[Chorus] IV I V vi`) and the screen follows along as you play.
- Import MPC `.progression` files (Edit set list → **+ MPC progressions**, or drop them on the page). Each becomes a song with its key and chord chart filled in, and Chord lock, Sloppy mode and pad 8 play the file's exact voicings.
- A pulsing green key marked L on the on-screen keyboard is the key to press for the next chord. It stays close to where your left hand last played; the same note in other octaves gets a faint dashed outline.
- Beat: drum styles in 4/4 (neo soul, boom bap, slow jam, trap, pop, funk, gospel, jazz, bossa, click) and 3/4 (slow ride + brush, jazz waltz, click) with tempo, tap tempo, fills every 4 bars and **Start on first note**. Space starts and stops it. Each song saves its own beat. **Drums to MPC** sends the beat as General MIDI drum notes on channel 10.
- Set list with per-song settings; switch with ◀ ▶, arrow keys, Page Up/Down (foot pedal) or knob 8.
- Built-in sounds, or send MIDI to MPC 3 (via the IAC Driver) or the MPK's 5-pin MIDI out.

## Typing in a chart

Tap **✎ Edit** in the progression box, type the chords separated by spaces, and press Enter. Two ways to write them:

- **Chord names:** `G Em C D`, `Cmaj7 Am7 Dm7 G7`, slash chords `C/E`. They stay on those notes; changing the Key asks whether to move them.
- **Roman numerals:** `I vi IV V`, counted from the song's Key. Upper case = major, lower case = minor; add `7`, `maj7`, `9`, `°` (diminished) or `ø` (half-diminished); `b` in front for a borrowed chord (`bVII`, `bIII`, `bVI`). They follow the Key by themselves.

**Sections:** put `[Verse]`, `[Chorus]`, `[Bridge]` (any name) in front of the chords they start. The strip groups them, and Song form can use the names.

**Nashville numbers** work too: `1 4 5`, `6m`, `2m7`, `b7`, counted from the Key's major scale (so in a minor key, write the tonic as `1m`). Any chord type can follow the number, and a slash takes a bass number: `b7sus13 5add2/7 1maj9`. Roman numerals take any chord type the same way (`ii11`, `bVIIsus13`, `IM7`); a lower-case numeral is minor, so `ii11` is a minor 11th. **Secondary chords:** a Roman numeral after a slash means "of": `V7/ii` is the V7 of ii (A7 in C), `V/V` is D in C. For a bass note under a numeral use a number: `Imaj7/3` is Cmaj7 with E in the bass. Like Roman numerals, Nashville numbers follow the Key.

| Nashville | 1 | 2m | 3m | 4 | 5 | 6m | 7ø | b7 | b3 | b6 |
|---|---|---|---|---|---|---|---|---|---|---|
| Roman | I | ii | iii | IV | V | vi | viiø | bVII | bIII | bVI |

**Pasting from other tools:** chords separated by long dashes paste as they are (`I—V—vi—IV`, `i—♭VII—♭VI—V`), and `12-bar-blues` expands to the twelve bars (I I I I IV IV I I V IV I V). Every seed of the [Akai MPC Chord Progression Generator](https://liotier.github.io/AkaiMPC/AkaiMPCChordProgressionGenerator/) pastes straight in (keep Scale on Major: its numerals count from the major scale and mark borrowed chords with ♭). Its exported `.progression` files import with **+ MPC files** too.

**Chord types** read in names, numerals and Nashville: major, `m`, `dim`, `aug`, `7`, `maj7`, `m7`, `m7b5` (also `m7(b5)`, `ø`), `dim7`, `mMaj7` (also `m(maj7)`), `m#5`, `6`, `m6`, `9`, `m9`, `maj9`, `add9` (`add2`), `madd9`, `sus2`, `sus4`, `7sus4`, `11`, `m11`, `13`, `m13`, `maj13`, `13sus4` (`sus13`), `maj9#11`, `5`. Capitals are fine (`CMaj9`, `BbSus13`, `EMin11`). Chart symbols work as well: `♭` `♯`, `-` for minor (`6-`, `2-11`), `Δ` for major 7 (`1Δ7`, `1Δ9`), `ø`/`ø7` half-diminished, `°`/`°7` diminished, and dashes between chords (`1 – 4 – 5`). A number straight before a chord type works too: `57` is the 5 chord with a 7th (G7 in C). Raised digits copied from a chart work too (`5⁷`, `1Δ⁹`). `%` repeats the chord before it: `2-7 – 57 – 1Δ7 – %` plays Dm7 G7 Cmaj7 Cmaj7.

**How many times to write a chord** depends on **Chords move** (right of Song form):

- **When I play them:** write each change once. `G Em C D` moves on each time you play the next chord.
- **Every bar (with the beat):** each chord name is one bar, so write a 2-bar chord twice. `G G Em Em` is two bars of G, then two of Em. (Every 2 bars: each name is two bars.)

**Repeats:** set **Song form** to **Custom…** and type the order with the section names, e.g. `Verse x2, Chorus x2` or `Verse x2, Chorus, Bridge, Chorus x2`.

### Worked example

A chart in G major where the verse is G (2 bars), Em (2 bars), C (2 bars), D (2 bars), played twice, and the chorus is C (1 bar), D (1 bar), G (2 bars), played twice:

1. Set **Key** to G, **Scale** to Major.
2. ✎ Edit, then either
   - names: `[Verse] G G Em Em C C D D [Chorus] C D G G`
   - numerals: `[Verse] I I vi vi IV IV V V [Chorus] IV V I I`
3. **Chords move:** Every bar (with the beat). **Song form:** Custom… `Verse x2, Chorus x2`.
4. Set the **Tempo** (or Tap it in along with the recording), tick **Start on first note** if you like, and press **▶ Beat**.
5. **+ Save as new song** and give it a name.

With **Sloppy mode** on, one finger on each chord's root is enough (G, E, C, D here); the green key shows which one is next.

## Record & loop

**⏺ Rec** (or the R key) records what Chord Stage plays: chords, arp, strum and melody. Press it again to stop, and the loop starts playing so you can solo over yourself. **▶ Loop** (L) starts and stops it, **✕ Clear** throws it away, and **⬇ MIDI file** downloads it as a .mid at the current tempo to drop into the MPC.

- With the **beat running**, recording starts on the next bar 1 and the loop is a whole number of bars, so it stays in time with the drums. Stopping just after a downbeat ends on that downbeat.
- With **no beat**, recording starts on your first note and the loop is exactly as long as you played.
- A waiting Rec blinks yellow. If you don't play a note within 20 seconds, it cancels itself, so a stray tap can't start recording later.
- The progression display follows the loop, so the chips, Up next and the green key show where the loop is.
- **🎵 Melody over** (M) turns the whole keyboard into a solo instrument: every key plays one note in the key, an octave higher, with no chords. Tap it again to go back. It turns itself off when you Clear or start a new recording, and Up next shows a reminder while it is on.
- The loop plays a little softer than you (70%), and your sustain pedal only holds what you play, not the loop.
- **The loop is saved with the song** it was recorded in: switch songs or reload and it's back, ready for ▶ Loop. A loop recorded to the beat stretches to the song's tempo if you change it. **✕ Clear** (or the MPK's Undo) asks before deleting a saved loop. Loops made in Free play aren't kept (there's no song to keep them in). Export backup includes the loops. Bass-guitar keys and the Aerophone aren't recorded in the loop.
- **⏺ Record audio** records everything Chord Stage plays (chords, melody, loop, drums, reverb) until you press **■ Stop audio**, then saves a WAV file named after the song and the time. WAV drops straight into the MPC as a sample. Only Chord Stage's own sound is recorded: with Built-in sound off and the MPC making the sound, record on the MPC instead.

## MPK knobs

K1 Volume (keys) · K2 Drums (the same as the Drums level slider, saved per song) · K3 Tone · K4 Release · K5 Sound · K6 Key · K7 Scale · K8 Song. The **mod wheel** sets Reverb. The boxes under the keyboard show each one's setting.

## MPK buttons, pads and encoder

These work right away on the MPK mini Plus II:

| Control | Does |
|---|---|
| Undo | ✕ Clear the loop |
| Loop | ▶ Loop on/off |
| Stop/Play | ▶ Beat start/stop |
| Record | ⏺ Rec start/stop |
| ⊕ | 🎵 Melody over on/off |
| Bank − / Bank + | Previous / next song |
| Tap Tempo | Tap in the tempo (2 or more taps) |
| Encoder (turn) | Tempo, 1 BPM per click |
| Pad bank B, pads 1–4 | ◀ Chord · Chord ▶ · Restart · STOP ALL |
| Pad bank B, pads 5–8 | Arp on/off · Strum on/off · Sloppy mode on/off · Chord lock on/off |

Press **PAD BANK A/B** to switch the pads to bank B; bank A plays chords as before. A short message at the top of the screen confirms what changed.

The **MPK buttons & bank-B pads** row under the knob boxes shows the mapping. Tap an action, then press any button that sends a MIDI CC (on the MPK or another keyboard) or a bank-B pad to put it there; tap an action twice to clear it. The encoder push and Shift are free; the encoder push can be assigned. The mapping is saved in the browser, not per song. OCT −/+, ARP, LATCH, CHORDS, SCALES, NOTE REPEAT and PLUGIN/DAW only change the MPK itself and send nothing.

## Bass sounds

**Bass keys** (⚙ Settings › Keys setup, or the bass menus when a PopuPiano is connected) have four sounds: **Left hand (piano)**, **Bass guitar**, **Deep bass** (round and heavy) and **808 sub** (the hip-hop/trap sub: a sine that drops into the note with a "boom", a long fading tail and a touch of grit so small speakers still hear it). The three bass sounds sit an octave below the piano left hand, in the C2 range, and send MIDI on channel 2. The PopuPiano's bars use the chosen bass sound too (Deep bass when Bass keys is set to the piano).

## PopuPiano bass bars

The PopuPiano's six bars on the left play **bass notes in the song's key**: bar 1 is the key's root, bar 2 the 2nd note of the scale, and so on up to bar 6, climbing like a scale (in C major: C D E F G A; in A minor: A B C D E F). They always play a real bass: **Deep bass** (a round, heavy synth bass that still comes through on small speakers), or **Bass guitar** if that's picked under **Bass keys**; the Bass keys style (single, octaves or root + 5th) applies too. They work whether or not a bass zone is set on the keyboard, and the Bass keys sound and style menus show whenever a PopuPiano is connected. For the deepest sound use **Single** notes: **Octaves** adds the note an octave up, which makes the bass sound higher. The bars send C–A on MIDI channel 2; Chord Stage recognises them by the PopuPiano's name.

## Song bar

The song bar shows the song's position in the set list, its name, a badge with its **key right now** (e.g. **C Major**: it follows the Key and Scale settings, so it stays right after a transpose), and the next song. **◀ ▶** switch songs, the **Songs…** dropdown jumps straight to any song by number (also in Stage view), and **Free play** leaves the set list.

## Free play

**Free play** on the song bar leaves the set list and just plays: the key, scale and sound stay, the progression goes, and every key plays its own chord in the key. The song itself isn't changed. ◀ ▶ (or Bank −/+) go back into your songs.

## Song keys: play a song freely

Tick **Song keys** (next to the progression) to play a song's sections in any order, with every chord on its own root key.

- **Section buttons** (Verse, Chorus, Bridge…) come from the `[Section]` names in the chart. Click one, or use ↑ ↓ or the MPK's ◀ Chord / Chord ▶ buttons. A chart without section names is one section, "Song".
- **Each chord plays from its root:** Bbmaj7 from Bb, Am7 from A, in any octave. The plain letter works too (B for Bbmaj7) unless the section has a chord on that note. Slash chords use the chord's root, not the bass (Dm/C from D). Other keys are silent.
- **Chords that share a root take turns in song order:** if the section goes Bbmaj7, Bb6, Am7, the Bb key plays Bbmaj7 and then Bb6. The name on the key is the one it plays next.
- The next chord in the song pulses green, but you can play any of them; the song carries on from the chord you played. **Restart** goes back to the section's first chord.
- **Melody at the same time:** set **Upper keys** to Melody (or Free) while Song keys is on. Keys from **Split at** (⚙ Settings › Keys setup) up then play single notes, and the chords stay below. Otherwise the whole keyboard plays chords. Saved with each song.
- **Lights for a song with a melody** (Happy Birthday, Gymnopédie No. 1): the melody note to play is blue and its key is marked R; the chord to play is green and its key is marked L. Without the beat they wait for you to play each one. With **▶ Beat** they move in time, looping the song: with **Start on first note** ticked it comes in on your first note, otherwise after a count-in. An outline shows what's coming next. A song with sections goes on to the next one by itself; pick a section to start there. In the song lines, – is a rest and ~ a note still held.
- **Practice** (songs with a melody): **Listen** plays the whole thing for you. **I play the melody** has the app play the chords, and **I play the chords** has it play the melody; only your hand's keys light up. Each starts from the section on screen after a bar of count-in; click it again to stop. **Repeat this section** stays in one section, with or without the beat. Slow it down with Tempo.
- Bass keys, Melody over, the Beat and the loop recorder work as usual. Song form and Chords move don't apply, so they're hidden. You can also hold a chord button on the screen to hear it.
- It's saved with the song. Files made from sheet music with the MPC plugin's `chart2progression.py` turn it on by themselves and set the Beat's BPM from the chart.

**Free play** on the song bar is something else: it leaves the song and plays the key's own chords.

## ⚙ Settings, themes and skins

The front page keeps what you use while playing: key, scale, sound, the key modes, Strum, Arp, Smooth voicing, the song bar, Beat, Rec / Loop, the progression and song form, the chord tiles and the keyboard. Everything you set once is under **⚙ Settings** (top right; **Edit set list** opens it too):

- **Look:** three themes, **Neon Stage** (dark and glowing, the original), **Warm Studio** (walnut, cream and amber) and **Daylight** (light, high contrast). A **skin image**: choose or drop a JPG or PNG and it fills the background, with the panels turning to frosted glass. **Darken image**, **Panel glass** and **Fit** (fill, fit whole image, tile) adjust it. The image is shrunk to at most 1920 px and kept on this device only. The big chord, Up next, the chord tiles and the keyboard keep their own colors over any image.
- **Set list:** **+ Ready-made songs**, **+ MPC files**, **+ Add folder**, **↻ Update from folder**, Export backup and Import sit above the song list and stay in view while you scroll it.
- **Keys setup:** Bass keys, Split at, 7th chords, Low root under chords.
- **Sound & MIDI out:** Send MIDI to, Built-in sound, Drums level, Fills every 4 bars, Drums to MPC.
- **Controllers:** the MPK buttons and bank-B pads mapping.

Esc closes Settings (and still stops every note).

## Adding a folder of progressions

**+ Add folder** adds every `.progression` and `.mpcpattern` file in a folder and its subfolders (up to three levels down). Songs already in the set list are refreshed, not duplicated. In Chrome on a computer the folder is remembered: **↻ Update from <folder>** adds anything new you've saved there (Chrome asks once per session to allow reading the folder). Chrome on Android can't remember folders; there, **+ MPC files** lets you select all the files in a folder at once.

## Changing the key of a song

Progressions written in Roman numerals follow the key by themselves. Progressions written with chord names (most MPC charts: `Bb Eb F7`) move with the key too: pick a new **Key** and Chord Stage asks whether to transpose the song. **OK** moves every chord and its voicing (the shorter way round), spelling chords outside the key with flats (Bb, Ab, Db in C major). **Cancel** keeps the chords and only changes the key, which is what you want when the key was guessed wrong. Knob K6 always transposes.

**Up next helps when something doesn't line up.** If a chart's chords mostly sit outside the Key (say the chords are in Db and the Key says C), Up next says so and offers **Use Db (keep chords)**. "Press Db4" names the exact key, octave included. If the next chord's root isn't on your chord keys at all, it says so, with a **Chord keys C3–B4** button that moves the bass keys below C3 and the melody keys up to C5 in one tap (or set them yourself in **⚙ Settings › Keys setup**).

## MPC patterns (.mpcpattern)

A `.mpcpattern` holds the notes as played, not chord names, so Chord Stage works the chords out: it looks at each half bar, finds the chord that best fits the notes sounding (triads, 7ths, 9ths, sus, add9, slash chords with the lowest note as the bass), keeps the pattern's own voicing, merges repeats, and guesses the key from all the notes. The result is a normal song with **Sloppy mode** on. Patterns without chords (drums, chopped samples, single-note melodies) are skipped with a note. Drop `.mpcpattern` files on the page, use **+ MPC files**, or put them in a folder with **+ Add folder**.

## Stage view

On a phone, Chord Stage switches to **Stage view** by itself: the song, the big chord with Up next, the progression and song form, the chord tiles, Beat, Rec / Loop and STOP ALL, in that order, with the settings hidden. On a tablet or computer, press **▣ Stage view** next to the Piano/Horn button. **⚙ All controls** brings everything back.

## Song form

**Song form** (under the progression) plays the progression as a song instead of one loop, then starts over:

- **3×, then down a step**: three times as written, once a whole step lower.
- **3×, then lift a half step (twice)**: the gospel-style key change, up a half step, then another.
- **3×, then up a 4th**: a key change up four steps (Eb to Ab).
- **3×, then a bridge**: a 4-chord bridge in the song's key (IV V iii vi in major, VI VII iv v in minor).
- **2×, bridge, down a step, home**.
- **Custom…**: type your own, parts separated by commas. `Main` is the whole progression, a `[Section]` name from the progression plays just that section, and `Bridge` uses your `[Bridge]` section or writes one. `x3` repeats a part, and `+2` / `-2` moves it up or down that many half steps. Example: `Main x3, Main -2, Bridge, Main +1`.

**Default for new songs:** ⚙ Settings › Set list › **Song form for new songs** (starts as **2×, bridge, down a step, home**). Songs added from MPC files or a folder, and charts typed in Free play, start with it. **Use it on every song** sets it on the whole set list in one go (it asks first). Any song can still have its own form: change Song form on the front page and save the song.

The bar shows each part, with the one you're in highlighted (and which pass, like 2/3), and the chord chips show that part's chords. Moved parts keep MPC voicings, shifted. Sloppy mode, pad 8 and Chord lock all follow the moved chords. Saved with each song.

## Chords move with the beat

**Chords move** (right of Song form) picks what moves the progression on:

- **When I play them** (the usual): play the next chord and the strip moves on.
- **Every bar (with the beat)**, **Every 2 bars** or **Every half bar**: once the beat is running, the progression moves by itself on the bar line, so you can strike each chord as often and in whatever rhythm you like (C C, C C, C C, C C in a 12-bar blues). Up next shows **This bar** and the key for it; the green key always plays the chord for the bar you're in. The change comes a moment before the downbeat, so a strike landing just early still gets the new chord. With **Start on first note**, the drums and the progression start together on your first chord. Stop the beat and it's back to moving when you play. Saved with each song.

## Smooth voicing

**Smooth voicing** (Piano, on by default) plays each chord in the inversion closest to the chord before it, so changes glide from one to the next instead of jumping up and down the keyboard, the way neo soul and gospel players voice-lead. The chord sits from E3 up and the bass note (or the slash-chord bass) sits in C2–B2 underneath. In a ii–V–I–vi–IV–V–I the notes move about a quarter as far as before. Untick it for plain root-position chords. Chords imported from MPC keep their exact voicings.

## Strum

**Strum** (Piano) rolls each chord from the bottom note up, like a classical pianist's rolled chord: Light (18 ms between notes), Medium (40 ms), Slow roll (80 ms) or Harp (140 ms). Let go early and the notes not yet played are skipped. Saved with each song. When Arp is on, Arp wins.

## Arp

**Arp** (Piano) plays every chord one note at a time, in time with the **Tempo**, from any keyboard. Choose Up, Down, Up & down or Random; 1/8, 1/8 triplet or 1/16; and 1 or 2 octaves. A low root under the chord holds as the bass while the rest arpeggiates. With the beat playing, the notes line up with the drums. Arp settings are saved with each song.

A keyboard's own arpeggiator works too. The MPK's **ARP** button just re-presses the key you hold, fast, so Chord Stage plays the whole chord on the first hit and then steps through its notes on each repeat. The speed comes from the MPK's tempo (tap tempo on the MPK), not Chord Stage's.

## Aerophone (wind)

When Chord Stage opens it asks **Piano** or **Horn**. Each one shows only its own controls. Piano has the key modes, split, bass keys and the on-screen keyboard. Horn has the horn sound, octave, chord-follow, Tune and the fingering view. The 🎹/🎺 button next to Guide switches between them.

Chord Stage can use a Roland Aerophone mini (or another wind controller) for the melody while the MPK plays chords and the beat runs.

1. Pair it on the Mac: open **Audio MIDI Setup**, choose **Window → Show MIDI Studio**, click the **Bluetooth** button and connect the Aerophone. Chrome then sees it like any other MIDI input.
2. Turn the Aerophone's own speaker down so only Chord Stage sounds.
3. Choose **Horn** at the start, then pick a voice under **Horn sound**: Recorder, Flute, Clarinet, Trumpet, Violin, Saw lead, Wind synth, Wind pad, or Same as Sound. Breath sets the volume of every horn sound. Trumpet, Saw lead and Wind synth also get brighter the harder you blow, and Wind synth has the resonant filter sweep of classic breath synths. Use **Octave up/down** if it sits too high or low.

**Flutter** (Horn) adds flutter-tonguing, the fast fluttering buzz a player makes rolling an R into the horn: **Light** or **Heavy**. It works on every horn sound (not on Same as Sound) and on the chords the horn plays. **Chord roll** (Horn) rolls the chords the horn plays (One note = one chord, or Root moves + plays chords) from the bottom note up, like the piano's Strum: Light, Medium, Slow roll or Harp. Both are saved with each song.

When the Aerophone is connected, the on-screen keyboard switches to **Aerophone fingering** diagrams, which follow Roland's AE-01 chart. There's a button to switch back, and one on the keyboard to switch over by hand.
- **Now:** the notes of the chord that's playing, each drawn as a fingering. The root has a green border.
- **Next:** the next chord's notes, dimmed.
- **You're playing:** the note you're blowing. It glows green when it's in the chord and gets a red border for a passing note.

Filled keys mean press. The gold small keys are the side keys: the upper one makes a note sharp, the lower one makes it flat.

The Aerophone drives the progression, since both your hands are on it. Blow the next chord's root note and hold it briefly; quick passing notes don't count. Chord Stage moves to that chord and lights its button. The setting next to Tune picks what you hear:
- **Root moves chords (silent)**, the default: only your wind instrument sounds.
- **Root moves + plays chords**: the chord also plays as backing and rings until the next one.
- **One note = one chord (C = key)**: each fingering plays a whole chord in the horn sound, and your breath swells it. The seven main fingerings C D E F G A B, closing the keys from the top down, are the key's chords I to vii in whatever key the song is in, so C is always home. Sharp and flat fingerings play the chord a half step away. With **Sloppy mode** on, the fingering for the next chord's root plays that exact chord from the progression and moves on, like the piano. The fingering view shows a **Chord map** of all seven, and the Blow next card shows which one to finger. Quick notes the Aerophone sends while your fingers are landing are skipped, so only the note you settle on sounds.
- **Melody only**: the Aerophone doesn't move the chords at all. A pulsing green **Blow next** fingering, first in the row, shows the note to blow, like the green L on the piano. For a slash chord such as Cmaj7/G, the bass note (G) works too.

If the notes come out shifted, the Aerophone's transpose is set away from C. On this one, a C fingering sent C#. Click **Tune** under Wind, finger C and blow. The app learns the offset and corrects every note; the button then shows it, e.g. "Tuned +1".

Connect it by **USB**. Bluetooth MIDI kept failing on this Mac. Quit Chrome before plugging it in, and untick **Discover USB devices** on `chrome://inspect`. Otherwise Chrome (or a running `adb`) grabs the Aerophone and no MIDI port appears.

Its notes always play one note at a time in the wind voice. They never trigger chords or move the progression. Breath sets the volume while you blow; Chord Stage reads breath from CC2, CC11 or aftertouch. The app recognises it by name ("Aerophone", "AE-01") or as soon as it sends breath. The status shows "MPK + Aerophone connected". If you send MIDI out, the wind part goes on channel 3, so the MPC can give it its own track.

## Songs

`songs/` holds ready-made songs. Add one with **Edit set list → + Ready-made songs**. To add a song to that menu, put its file in `songs/` and run `python3 tools/ready_songs.py`, which writes it into `index.html`.

- **Happy Birthday.progression**: in C major, 3/4, with Song keys on. Three chords, C, G7 and F, one per bar except the second-to-last (C for two beats, G7 for one): C G7 G7 C C F C-G7 C. The melody is written line by line with its words and chords, and the keys from C4 up play single notes for it.

- **Gymnopedie No 1.progression**: Satie's Gymnopédie No. 1, all 78 bars (with the repeat and both endings) and Satie's own left-hand voicings. Chords were read from the public-domain [Mutopia Project](https://www.mutopiaproject.org) edition. It loads in D major at 70 BPM with the Slow 3/4 beat, waiting for your first chord. Song keys is on: each chord plays from its own root key, and the keys from C4 up play the melody, which is Satie's own top line from the same edition. Upper keys is on Free, because the middle part has C and F naturals that aren't in D major. The sections follow the score: Intro, Theme, Middle, Ending 1, then Intro 2, Theme 2, Middle 2, Final ending.

A `.progression` file may carry an optional `chordStage` block (`bpm`, `beatStyle`, `beatAuto`, `sound`, `songKeys`, `songMel`, `tune`, …) and a `section` name per chord; MPC's own files simply don't have them. `tune` is the melody that Song keys shows: MIDI note numbers with dots between notes and `|` between chords, starting with the pickup; `/` before a note starts a new line (`67.67|69.67.72|71./67.67`). `words` has one word or syllable per note, `times` the beats each note lasts (the lights need it to run with the beat). In `tune`, `r` is a rest and `~` holds the note before; both have a place in `times` but not in `words`. A ready-made song also has `rev`: raise it when you change the song, and set lists that already have it update when the page opens.

## Install (Android, Mac)

**Bluetooth keyboards (PopuPiano):** when no keyboard is found, Chord Stage shows a yellow reminder with the steps. On a Mac, Bluetooth MIDI keyboards only appear after **Audio MIDI Setup → Window → Show MIDI Studio → Bluetooth → Connect**. On Android, connect them in **MIDI BLE Connect**. Either way, disconnect the keyboard from the MPC first: Bluetooth MIDI connects to one device at a time.


Chord Stage is live at **https://germanikkus-music.github.io/chord-stage/** (GitHub Pages, from `main`). Open it in Chrome and choose **⋮ → Install app** (Android) or the install icon in the address bar (Mac). It opens full screen with its own icon and works offline; each push to `main` shows up the next time it opens with internet. Songs live in each browser separately, so move them with **Export** / **Import**. On Android, connect keyboards and the Aerophone by USB (OTG), and use wired audio: a Bluetooth speaker adds about 0.2 s of delay.

## Run

Open `index.html` in Chrome (Safari has no Web MIDI) and allow MIDI access. Click once to start sound. **Esc** stops all notes.

Set lists live in Chrome's local storage. Use **Export backup** to keep a copy.

## Guide

A color-coded quick guide with an annotated screenshot: open **Guide** next to the logo, or `docs/guide.html`. A printable copy is in `docs/Chord Stage Guide.pdf`.
