import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

from spell_vi import spell_rime, spell_word


class TestSpellViSGK(unittest.TestCase):
    def test_simple_vowels_and_tones(self) -> None:
        self.assertEqual(spell_word("dê")["tts"], "dờ ê dê.")
        self.assertEqual(spell_word("bò")["tts"], "bờ o bo. huyền bò.")
        self.assertEqual(spell_word("cá")["tts"], "cờ a ca. sắc cá.")
        self.assertEqual(spell_word("chó")["tts"], "chờ o cho. sắc chó.")

    def test_compound_rimes_and_checked_sac(self) -> None:
        self.assertEqual(spell_word("mướp")["tts"], "ư ơ pờ ướp. mờ ướp mướp. sắc mướp.")
        self.assertEqual(spell_word("bước")["tts"], "ư ơ cờ ước. bờ ước bước. sắc bước.")
        self.assertEqual(spell_word("cặp")["tts"], "á pờ ắp. cờ ắp cắp. nặng cặp.")
        self.assertEqual(spell_word("hồng")["tts"], "ô ngờ ông. hờ ông hông. huyền hồng.")
        self.assertEqual(spell_word("chuông")["tts"], "u ô ngờ uông. chờ uông chuông.")

    def test_gi_orthographic_elision(self) -> None:
        self.assertEqual(spell_word("giếng")["tts"], "i ê ngờ iêng. giờ iêng giêng. sắc giếng.")
        self.assertEqual(spell_word("giết")["tts"], "i ê tờ iết. giờ iết giết. sắc giết.")
        self.assertEqual(spell_word("giếc")["tts"], "i ê cờ iếc. giờ iếc giếc. sắc giếc.")
        self.assertEqual(spell_word("gì")["tts"], "giờ i gi. huyền gì.")
        self.assertEqual(spell_word("gìn")["tts"], "i nờ in. giờ in gin. huyền gìn.")
        self.assertEqual(spell_word("giữ")["tts"], "giờ ư giư. ngã giữ.")

    def test_qu_k_gh_ngh_rules(self) -> None:
        self.assertEqual(spell_word("quạt")["tts"], "a tờ át. quờ át quát. nặng quạt.")
        self.assertEqual(spell_word("quê")["tts"], "quờ ê quê.")
        self.assertEqual(spell_word("quyển")["tts"], "u i ê nờ uyên. quờ uyên quyên. hỏi quyển.")
        self.assertEqual(spell_word("kiến")["tts"], "i ê nờ iên. ca iên kiên. sắc kiến.")
        self.assertEqual(spell_word("ghế")["tts"], "gờ ê ghê. sắc ghế.")
        self.assertEqual(spell_word("nghệ")["tts"], "ngờ ê nghê. nặng nghệ.")

    def test_onsetless_syllables(self) -> None:
        self.assertEqual(spell_word("yên")["tts"], "i ê nờ yên.")
        self.assertEqual(spell_word("áo")["tts"], "a o ao. sắc áo.")

    def test_rime_spelling(self) -> None:
        self.assertEqual(spell_rime("ươp")["tts"], "ư ơ pờ ướp.")
        self.assertEqual(spell_rime("ong")["tts"], "o ngờ ong.")
        self.assertEqual(spell_rime("uyêt")["tts"], "u i ê tờ uyết.")
        self.assertEqual(spell_rime("on")["tts"], "o nờ on.")


if __name__ == "__main__":
    unittest.main()
