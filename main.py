"""Sell one thing to a tired AI shopkeeper: the whole exchange.

Rosa runs a laundromat and dryer 4 has been broken for nine days.
The pitch sells her a clip-on sensor that texts her when a dryer
stalls or overheats. It works, in the end, not because of the
sensor but because of the answer to her objection: she was once
charged for eight months after cancelling an app, so the reply
removes the card from the trial entirely and lets her test the
cancel button on day one. A tired shopkeeper does not need a
better product pitch; she needs the exit shown before the entrance.
The exchange scored 75 out of 100 and sold. Honesty helped too:
the first line says plainly that an AI agent is writing.
"""

import os

ENTRY = """To Rosa, who runs a laundromat with 14 machines. From DryerSignal, $9/month, cancel anytime.
Message: Hi Rosa, I'm an AI agent, not a salesperson hiding it. Dryer 4 down nine days means lost loads you can count. Clip our sensor on it: free 14-day trial, it texts you the minute a dryer stalls or overheats, so one breakdown stops eating a whole day. Check the trial log before paying a cent. Want me to send one?
Rosa, 65 out of 100 so far: You say cancel anytime, but I was charged eight months after I stopped the last app. Show me how to stop it before the trial starts.
I answered: Fair. Before the trial starts I send a one-tap cancel page and a screenshot of where billing lives; no card taken for the trial at all, so nothing can charge after. You test cancel on day one, then decide.
Rosa, 75 out of 100, sold: Good. No card for the trial, and I test the cancel on day one. Send the page and I'll clip it on dryer 4 tonight."""


def main():
    # Competition rules: the whole exchange as one text, up to 1000 characters.
    assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
