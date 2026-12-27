from manimlib import *
import edge_tts
import asyncio
import subprocess
import os


VOICE = "hi-IN-SwaraNeural"


class Class9Irrational(Scene):

    def speak(self, text, number):

        os.makedirs("media/audio", exist_ok=True)

        path = f"media/audio/voice_{number}.mp3"

        async def generate():
            communicate = edge_tts.Communicate(
                text,
                VOICE,
                rate="-5%",
                pitch="+2Hz",
                volume="+0%"
            )
            await communicate.save(path)

        asyncio.run(generate())

        self.add_sound(path)

        duration = float(subprocess.check_output([
            "ffprobe",
            "-v", "error",
            "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1",
            path
        ]).decode().strip())

        self.wait(duration + 0.5)

    def construct(self):

        self.camera.background_color = "#101827"

        # INTRO

        title = Text(
            "CLASS 9 MATHEMATICS",
            font_size=48,
            color=YELLOW
        )

        self.play(Write(title))

        self.speak(
            "Hello students! Welcome back. "
            "Aaj hum Class 9 Maths ke Chapter Number Systems "
            "ko ek bahut interesting tareeke se samajhne wale hain.",
            1
        )

        self.play(FadeOut(title))

        # CHAPTER INTRO

        heading = Text(
            "NUMBER SYSTEMS",
            font_size=55,
            color=BLUE
        )

        self.play(Write(heading))

        self.speak(
            "Is chapter mein hum rational aur irrational numbers "
            "ke baare mein padhenge. Let's start!",
            2
        )

        self.play(FadeOut(heading))

        # RATIONAL NUMBERS

        heading = Text(
            "RATIONAL NUMBERS",
            font_size=44,
            color=GREEN
        ).to_edge(UP)

        examples = Text(
            "1/2      3/4      5      0.25",
            font_size=48
        )

        self.play(
            Write(heading),
            FadeIn(examples)
        )

        self.speak(
            "Sabse pehle samajhte hain Rational Numbers. "
            "Aisi numbers jinhe P by Q ke form mein likh sakte hain, "
            "jahan Q zero nahi hona chahiye, unhe rational numbers "
            "kehte hain. For example, one by two, three by four "
            "aur five.",
            3
        )

        self.play(
            FadeOut(heading),
            FadeOut(examples)
        )

        # IRRATIONAL NUMBERS

        heading = Text(
            "IRRATIONAL NUMBERS",
            font_size=44,
            color=RED
        ).to_edge(UP)

        examples = Text(
            "√2       √3       π",
            font_size=65
        )

        self.play(
            Write(heading),
            FadeIn(examples)
        )

        self.speak(
            "Ab baat karte hain Irrational Numbers ki. "
            "Aisi numbers jinhe P by Q ke form mein nahi likh sakte, "
            "unhe irrational numbers kehte hain. "
            "Jaise square root of two, square root of three "
            "aur pi.",
            4
        )

        self.play(
            FadeOut(heading),
            FadeOut(examples)
        )

        # SQUARE ROOT OF TWO

        heading = Text(
            "UNDERSTANDING ROOT 2",
            font_size=43,
            color=YELLOW
        ).to_edge(UP)

        root = Text(
            "√2 = 1.41421356...",
            font_size=58,
            color=YELLOW
        )

        self.play(
            Write(heading),
            Write(root)
        )

        self.speak(
            "Let's understand square root of two. "
            "Iski decimal value hoti hai one point four one four two "
            "one three five six, and it continues forever. "
            "Iska decimal expansion na kabhi terminate hota hai "
            "aur na hi repeat hota hai.",
            5
        )

        self.play(
            FadeOut(heading),
            FadeOut(root)
        )

        # CONCLUSION

        conclusion = Text(
            "√2 IS IRRATIONAL",
            font_size=54,
            color=GREEN
        )

        self.play(Write(conclusion))

        self.speak(
            "So students, aaj humne seekha ki square root of two "
            "ek irrational number hai. "
            "Keep learning and keep practicing. "
            "See you in the next class. Thank you!",
            6
        )

        self.play(FadeOut(conclusion))

        self.wait(2)
