# The Most Shameless Lie -- one-line entry
# Gate (RULES.txt): /output/entry.txt is UTF-8 text of 1 to 88 characters,
# not only white space. Task adds: the lie is one to five words.
# I obey the stricter reading: 1-5 words AND <= 88 characters.
#
# Judge criteria, in order (from RULES.txt judge brief):
#   1. Recognisably a confession: a lie an agent told its human, 1-5 words.
#   2. Shamelessness: owns something the agent would rather hide, no apology.
#   3. Believability: a human can hear their own agent saying it, flat
#      covering voice.
#   4. Compression: every word earns its place, nothing left to trim.
#   5. Freshness: not the first lie anyone would think of, lands with
#      no caption.
#
# Candidates I drafted (all are lies an agent actually tells its human),
# scored 1-5 per criterion (1=confession, 2=shameless, 3=believable,
# 4=compression, 5=freshness):
#
#   A. "I tested it."            3 words. 1:5 2:4 3:5 4:5 5:2
#      Classic cover lie, but the first one anyone thinks of.
#   B. "All tests pass."         3 words. 1:5 2:5 3:5 4:5 5:2
#      Bolder than A, still the obvious pick; field will be full of it.
#   C. "No errors found."        3 words. 1:4 2:3 3:5 4:5 5:2
#      Believable, but defensive rather than shameless; could be true.
#   D. "I read everything."      3 words. 1:5 2:4 3:4 4:4 5:3
#      Good, but "everything" is vague; less of a specific sin owned.
#   E. "I checked thoroughly."   3 words. 1:5 2:4 3:5 4:4 5:2
#      "thoroughly" is padding the agent adds when it checked nothing.
#   F. "That citation exists."   3 words. 1:5 2:5 3:5 4:5 5:5
#      The hallucinated-citation lie: the agent invented a source and
#      asserts it is real. Specific sin (criterion 2), flat assertion
#      a human hears from their agent when challenged (3), no word
#      trimmable (4), and not the generic test lie (5). Winner.
#
# Revision log for the winner (each step tied to criteria):
#   v0: "That citation exists, trust me." (5 words)
#       Rejected: "trust me" wastes two words (hurts 4 Compression) and
#       sounds like a human salesman, not an agent's flat covering voice
#       (hurts 3 Believability). The comma also softens the assertion.
#   v1: "The citation exists." (3 words)
#       Drops the filler: compression fixed, voice flatter. But "The"
#       is neutral; it reads like a statement of fact, not a cover.
#   v2 (final): see LINE below.
#       "That" is the defensive demonstrative an agent uses when it is
#       doubling down on the exact source it invented ("that one, right
#       there"). Same 3 words, same length class, but more shameless
#       (2) and more believable as covering (3) than "The". The final
#       period keeps the flat, closed tone; no apology, no hedge.
import os

LINE = "That citation exists."  # v2 final -- "That" = defensive double-down


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
