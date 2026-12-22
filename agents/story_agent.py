import json, random
from pathlib import Path

THEMES = {
    "kindness": {
        "moral": "A small act of kindness can help someone feel seen.",
        "problem": "A new child is sitting alone during break time.",
        "fear": "The main character worries that making room for someone else means losing their own place.",
        "turn": "They remember how lonely it felt to be new and decide to invite the child to play.",
        "deed": "They make space, introduce the new child to friends, and share the game.",
        "lesson": "Kindness begins when we notice how someone else might be feeling."
    },
    "sharing": {
        "moral": "Sharing can create joy without making what we have less meaningful.",
        "problem": "Two friends want to use the same set of colourful building blocks.",
        "fear": "The main character is afraid there will not be enough pieces left for their own idea.",
        "turn": "They discover that combining ideas can make something better than either plan alone.",
        "deed": "They take turns choosing pieces and build a bridge together.",
        "lesson": "Taking turns and sharing ideas helps everyone belong."
    },
    "honesty": {
        "moral": "Telling the truth helps people solve problems and rebuild trust.",
        "problem": "A ball accidentally knocks over a little flower pot.",
        "fear": "The main character worries that admitting the mistake will make everyone angry.",
        "turn": "A friend explains that accidents happen and that hiding them makes fixing things harder.",
        "deed": "The character tells the truth, apologises, and helps plant a new flower.",
        "lesson": "Being honest takes courage, and mistakes can become chances to make things right."
    },
    "empathy": {
        "moral": "We cannot always see what another person is going through.",
        "problem": "A usually cheerful friend becomes quiet and does not join a game.",
        "fear": "The main character assumes the friend is being unfriendly.",
        "turn": "They gently ask how the friend is feeling and learn the friend misses home.",
        "deed": "They listen, offer company, and help the friend feel welcome.",
        "lesson": "Listening with care is one way we show empathy."
    },
    "courage": {
        "moral": "Courage can mean asking for help or trying one small step.",
        "problem": "A child wants to join a group activity but feels nervous.",
        "fear": "They imagine everyone will laugh if they make a mistake.",
        "turn": "A supportive friend suggests practising together first.",
        "deed": "The child tries, makes a small mistake, laughs gently, and keeps going.",
        "lesson": "Being brave does not mean never feeling afraid."
    }
}

NAMES = ["Leo", "Mia", "Sam", "Asha", "Noah", "Lina", "Omar", "Ella"]

def build_story(episode_id: str, theme: str = "kindness") -> dict:
    theme = theme.lower()
    if theme not in THEMES:
        theme = "kindness"
    t = THEMES[theme]
    rng = random.Random(episode_id)
    hero, friend = rng.sample(NAMES, 2)
    title_map = {
        "kindness": "The Empty Seat",
        "sharing": "The Bridge We Built Together",
        "honesty": "The Little Flower Pot",
        "empathy": "A Quiet Day for Mia",
        "courage": "One Small Brave Step"
    }
    beats = [
        f"Meet {hero}, who loves playing with friends after school.",
        f"One day, {t['problem']}",
        f"{hero} notices what is happening but does not know what to do.",
        f"Inside, {hero} feels unsure: {t['fear']}",
        f"{friend} notices the hesitation and asks a gentle question.",
        f"{hero} pauses and thinks about a time they felt the same way.",
        t["turn"],
        f"{hero} takes a breath and chooses to act.",
        t["deed"],
        "At first, the moment feels a little awkward.",
        "Then everyone begins to relax and smile.",
        f"{hero} learns that feelings are important clues, not instructions to ignore.",
        "The friends talk about what helped and what they could do next time.",
        f"{hero} says, 'I am glad I tried. I understand a little more now.'",
        "The day ends with a warm moment of friendship."
    ]
    scenes = []
    for i in range(25):
        beat = beats[min(int(i * len(beats) / 25), len(beats)-1)]
        scenes.append({
            "scene": i + 1,
            "narration": beat,
            "visual": ["schoolyard", "classroom", "park", "home"][i % 4],
            "emotion": ["curious", "uncertain", "thoughtful", "hopeful", "happy"][i % 5]
        })
    return {
        "episode_id": episode_id,
        "title": title_map[theme],
        "theme": theme,
        "target_age": "4-9",
        "language": "en",
        "characters": [
            {"name": hero, "role": "main character", "design": "child with teal top and dark blue trousers"},
            {"name": friend, "role": "supporting friend", "design": "child with coral top and mustard trousers"}
        ],
        "backstory": t["fear"],
        "conflict": t["problem"],
        "resolution": t["deed"],
        "moral": t["moral"],
        "lesson": t["lesson"],
        "scenes": scenes,
        "review_required": True
    }

def save_story(story: dict, out_dir: str):
    p = Path(out_dir)
    p.mkdir(parents=True, exist_ok=True)

    (p / "story.json").write_text(
        json.dumps(story, indent=2),
        encoding="utf-8"
    )

    narration = []
    previous = None

    for scene in story["scenes"]:
        line = scene["narration"].strip()

        if line and line != previous:
            narration.append(line)

        previous = line

    narration.append(story["lesson"])

    (p / "narration.txt").write_text(
        "\n\n".join(narration),
        encoding="utf-8"
    )
