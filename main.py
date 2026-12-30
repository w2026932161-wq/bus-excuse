import os
sentence = "Sorry, I almost mistook your flagging-down wave for you doing the 6-7, so I just kept rolling."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(sentence)
