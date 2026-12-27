from manimlib import *
from gtts import gTTS
import os
import subprocess

class Class9Irrational(Scene):

    def speak(self, text, number):
        os.makedirs("media/audio", exist_ok=True)

        path = f"media/audio/voice_{number}.mp3"

        gTTS(text=text, lang="hi", slow=False).save(path)

        self.add_sound(path)

        duration = float(subprocess.check_output([
            "ffprobe", "-v", "error",
            "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1",
            path
        ]).decode().strip())

        self.wait(duration + 0.3)

    def construct(self):

        self.camera.background_color = "#101827"

        title = Text(
            "संख्या पद्धति",
            font_size=64
        )

        title.set_color(YELLOW)

        self.play(Write(title))
        self.speak(
            "नमस्कार विद्यार्थियों! आज हम कक्षा नौवीं की गणित के "
            "पहले अध्याय संख्या पद्धति को समझेंगे।",
            1
        )

        self.play(
            title.animate.scale(0.65).to_edge(UP)
        )

        heading = Text(
            "परिमेय और अपरिमेय संख्याएँ",
            font_size=42
        )

        self.play(Write(heading))

        self.speak(
            "संख्याओं को मुख्य रूप से परिमेय और अपरिमेय संख्याओं "
            "में बाँटा जाता है।",
            2
        )

        self.play(
            heading.animate.scale(0.7).to_edge(UP)
        )

        rational = Text(
            "परिमेय संख्या: 1/2, 3/4, 5",
            font_size=36,
            color=GREEN
        ).shift(UP * 0.7)

        irrational = Text(
            "अपरिमेय संख्या: √2, √3, π",
            font_size=36,
            color=RED
        ).shift(DOWN * 0.7)

        self.play(FadeIn(rational))
        self.speak(
            "जिन संख्याओं को पी बटे क्यू के रूप में लिखा जा सकता है, "
            "जहाँ क्यू शून्य नहीं है, वे परिमेय संख्याएँ कहलाती हैं।",
            3
        )

        self.play(FadeIn(irrational))
        self.speak(
            "जिन संख्याओं को पी बटे क्यू के रूप में नहीं लिखा जा सकता, "
            "वे अपरिमेय संख्याएँ कहलाती हैं।",
            4
        )

        self.play(
            FadeOut(rational),
            FadeOut(irrational)
        )

        root = Text(
            "√2 = 1.41421356...",
            font_size=58,
            color=YELLOW
        )

        self.play(Write(root))

        self.speak(
            "उदाहरण के लिए, रूट दो एक अपरिमेय संख्या है। "
            "इसके दशमलव विस्तार में अंक कभी समाप्त नहीं होते "
            "और न ही कोई निश्चित क्रम दोहराते हैं।",
            5
        )

        self.play(
            root.animate.scale(0.8).shift(UP)
        )

        conclusion = Text(
            "याद रखें: √2 एक अपरिमेय संख्या है।",
            font_size=34,
            color=GREEN
        ).shift(DOWN)

        self.play(Write(conclusion))

        self.speak(
            "तो विद्यार्थियों, आज हमने सीखा कि रूट दो एक अपरिमेय संख्या है। "
            "अगली कक्षा में हम कुछ और रोचक उदाहरण समझेंगे। धन्यवाद!",
            6
        )

        self.play(
            FadeOut(root),
            FadeOut(conclusion),
            FadeOut(title)
        )

        self.wait(2)
