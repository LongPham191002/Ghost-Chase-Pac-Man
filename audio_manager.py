
from pathlib import Path
import pygame


class AudioManager:
    """
    Audio Manager for Ghost Chase.

    Features:
    - Background music for menu and gameplay.
    - Sound effects for game actions.
    - Smooth music transitions.
    - Music and SFX volume control.
    - Mute / unmute support.
    - Safe handling of missing audio files.
    - Safe handling of unavailable audio devices.

    Required directory:

    GHOST-CHASE-AI/
        audio_manager.py
        assets/
            audio/
                menu_music.wav
                game_music.wav
                click.wav
                start.wav
                eat.wav
                powerup.wav
                victory.wav
                game_over.wav
    """

    def __init__(self, base_dir=None):

        # --------------------------------------------------
        # 1. PATH CONFIGURATION
        # --------------------------------------------------

        self.base_dir = (
            Path(base_dir).resolve()
            if base_dir
            else Path(__file__).resolve().parent
        )

        self.audio_dir = self.base_dir / "assets" / "audio"

        # --------------------------------------------------
        # 2. AUDIO SETTINGS
        # --------------------------------------------------

        self.enabled = False

        self.music_volume = 0.35
        self.sfx_volume = 0.65

        self.muted = False

        self.current_track = None
        self.music_paused = False

        self.sounds = {}

        # --------------------------------------------------
        # 3. INITIALIZE AUDIO SYSTEM
        # --------------------------------------------------

        self._initialize_audio()

    # ======================================================
    # INITIALIZATION
    # ======================================================

    def _initialize_audio(self):

        try:

            if not pygame.mixer.get_init():

                pygame.mixer.init(
                    frequency=44100,
                    size=-16,
                    channels=2,
                    buffer=512
                )

            pygame.mixer.set_num_channels(16)

            self.enabled = True

            print("[AUDIO] Audio system initialized.")

            self._load_sounds()

        except (pygame.error, OSError) as exc:

            self.enabled = False

            print(
                f"[AUDIO] Audio unavailable. "
                f"Game will run silently: {exc}"
            )

    # ======================================================
    # LOAD SOUND EFFECTS
    # ======================================================

    def _load_sounds(self):

        sound_files = {

            "click": "click.wav",

            "start": "start.wav",

            "eat": "eat.wav",

            "powerup": "powerup.wav",

            "victory": "victory.wav",

            "game_over": "game_over.wav",

        }

        for name, filename in sound_files.items():

            path = self.audio_dir / filename

            if not path.exists():

                print(
                    f"[AUDIO] Missing sound: {filename}"
                )

                continue

            try:

                sound = pygame.mixer.Sound(str(path))

                sound.set_volume(
                    0 if self.muted else self.sfx_volume
                )

                self.sounds[name] = sound

                print(
                    f"[AUDIO] Loaded: {filename}"
                )

            except (pygame.error, OSError) as exc:

                print(
                    f"[AUDIO] Could not load "
                    f"{filename}: {exc}"
                )

    # ======================================================
    # PLAY SOUND EFFECT
    # ======================================================

    def play(self, name):

        if not self.enabled or self.muted:
            return

        sound = self.sounds.get(name)

        if sound is None:

            return

        try:

            sound.play()

        except pygame.error as exc:

            print(
                f"[AUDIO] Could not play "
                f"sound '{name}': {exc}"
            )

    # ======================================================
    # BACKGROUND MUSIC
    # ======================================================

    def set_music(self, track):

        """
        Supported tracks:

        set_music("menu")
        set_music("game")
        set_music(None)
        """

        if not self.enabled:
            return

        # Stop music.

        if track is None:

            self.current_track = None
            self.music_paused = False

            try:

                pygame.mixer.music.fadeout(500)

            except pygame.error:
                pass

            return

        # Validate track name.

        if track not in ("menu", "game"):

            print(
                f"[AUDIO] Unknown music track: {track}"
            )

            return

        # Avoid restarting the same track unnecessarily.

        if track == self.current_track:

            if self.music_paused:
                return

            if pygame.mixer.music.get_busy():
                return

        # Locate audio file.

        ogg_path = (
            self.audio_dir / f"{track}_music.ogg"
        )

        wav_path = (
            self.audio_dir / f"{track}_music.wav"
        )

        if ogg_path.exists():

            path = ogg_path

        elif wav_path.exists():

            path = wav_path

        else:

            print(
                f"[AUDIO] Missing background music: "
                f"{track}_music.ogg / {track}_music.wav"
            )

            try:
                pygame.mixer.music.stop()
            except pygame.error:
                pass

            self.current_track = None

            return

        # Start background music.

        try:

            pygame.mixer.music.load(str(path))

            pygame.mixer.music.set_volume(
                0 if self.muted else self.music_volume
            )

            pygame.mixer.music.play(
                loops=-1,
                fade_ms=700
            )

            self.current_track = track
            self.music_paused = False

            print(
                f"[AUDIO] Playing music: {path.name}"
            )

        except (pygame.error, OSError) as exc:

            print(
                f"[AUDIO] Could not play music "
                f"{path.name}: {exc}"
            )

    # ======================================================
    # TOGGLE MUSIC
    # ======================================================

    def toggle_music(self):

        if not self.enabled:
            return

        try:

            if self.music_paused:

                pygame.mixer.music.unpause()

                self.music_paused = False

                return

            if pygame.mixer.music.get_busy():

                pygame.mixer.music.pause()

                self.music_paused = True

            elif self.current_track:

                self.set_music(self.current_track)

        except pygame.error as exc:

            print(
                f"[AUDIO] Music toggle error: {exc}"
            )

    # ======================================================
    # MUSIC VOLUME
    # ======================================================

    def set_music_volume(self, volume):

        """
        Volume range: 0.0 - 1.0
        """

        volume = max(
            0.0,
            min(1.0, float(volume))
        )

        self.music_volume = volume

        if not self.enabled:
            return

        try:

            pygame.mixer.music.set_volume(
                0 if self.muted else self.music_volume
            )

        except pygame.error as exc:

            print(
                f"[AUDIO] Music volume error: {exc}"
            )

    # ======================================================
    # SOUND EFFECT VOLUME
    # ======================================================

    def set_sfx_volume(self, volume):

        """
        Volume range: 0.0 - 1.0
        """

        volume = max(
            0.0,
            min(1.0, float(volume))
        )

        self.sfx_volume = volume

        for sound in self.sounds.values():

            try:

                sound.set_volume(
                    0 if self.muted else self.sfx_volume
                )

            except pygame.error:
                pass

    # ======================================================
    # MUTE / UNMUTE
    # ======================================================

    def set_muted(self, muted):

        self.muted = bool(muted)

        if not self.enabled:
            return

        try:

            music_volume = (
                0 if self.muted
                else self.music_volume
            )

            pygame.mixer.music.set_volume(
                music_volume
            )

            sfx_volume = (
                0 if self.muted
                else self.sfx_volume
            )

            for sound in self.sounds.values():

                sound.set_volume(sfx_volume)

        except pygame.error as exc:

            print(
                f"[AUDIO] Mute error: {exc}"
            )

    def toggle_mute(self):

        self.set_muted(not self.muted)

    # ======================================================
    # STATUS
    # ======================================================

    def is_music_playing(self):

        if not self.enabled:
            return False

        if self.music_paused:
            return False

        try:

            return pygame.mixer.music.get_busy()

        except pygame.error:
            return False

    # ======================================================
    # CLEANUP
    # ======================================================

    def close(self):

        if not self.enabled:
            return

        try:

            pygame.mixer.music.stop()

            pygame.mixer.stop()

            self.sounds.clear()

            self.current_track = None
            self.music_paused = False

            print("[AUDIO] Audio manager closed.")

        except pygame.error as exc:

            print(
                f"[AUDIO] Cleanup error: {exc}"
            )
