import os

RECIPE = """A cool citrus-woody blend in the spirit of Bleu de Chanel, 50 g total.
Weigh into a clean glass bottle, base first: cedarwood 2.4 g, sandalwood 1.6 g,
incense 0.5 g. Add the heart: ginger 0.6 g. Finish with the top: grapefruit
1.8 g, lemon 1.2 g, mint 0.4 g. Top up with 41.5 g perfumer's alcohol (about
17% fragrance), cap, and shake for a full minute. Rest it 48 hours, shake
again, then macerate in a dark cupboard for 3 weeks, shaking once a day for
the first week. The sharp citrus settles into the dry woods over that time;
filter through a coffee filter if it clouds, then decant into a 50 ml spray bottle.
Safety: patch-test a drop on your inner wrist and wait 24 hours before wearing
it, and keep it off broken or freshly shaved skin."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
