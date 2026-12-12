from __future__ import annotations

from typing import Dict

MORSE: Dict[str, str] = {
    "A":".-","B":"-...","C":"-.-.","D":"-..","E":".","F":"..-.","G":"--.","H":"....","I":"..","J":".---",
    "K":"-.-","L":".-..","M":"--","N":"-.","O":"---","P":".--.","Q":"--.-","R":".-.","S":"...","T":"-",
    "U":"..-","V":"...-","W":".--","X":"-..-","Y":"-.--","Z":"--..",
    "0":"-----","1":".----","2":"..---","3":"...--","4":"....-","5":".....","6":"-....","7":"--...","8":"---..","9":"----.",
    ".":".-.-.-",",":"--..--","?":"..--..","!":"-.-.--","/":"-..-.","@":".--.-.","(":"-.--.",")":"-.--.-",
    "&":".-...",":":"---...",";":"-.-.-.","=":"-...-","+":".-.-.","-":"-....-","_":"..--.-",
    "\"":".-..-.","$":"...-..-"," ":"/"
}


MORSE_R: Dict[str, str] = {v: k for k, v in MORSE.items()}


def morsee(t: str) -> str:
    return " ".join(MORSE.get(c.upper(), f"[?{c}]") for c in t)


def morsed(t: str) -> str:
    result = []
    for word in t.strip().split(" / "):
        for token in word.strip().split():
            result.append(MORSE_R.get(token, f"[?{token}]"))
        result.append(" ")
    return "".join(result).strip()
