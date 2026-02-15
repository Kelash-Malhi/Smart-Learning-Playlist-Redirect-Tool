# learn what you want...

import webbrowser
print()
print("welcome to the smart learning!")
print()


to_learn = input("what do you want to learn today?").lower()

python_yt = ["python", "python programming", "python oop", "python by harry", "learn python"]
java_yt = ["java", "java programming", "java oop", "java by harry", "learn java"]
cpp_yt = ["c++", "cpp", "c++ programming", "c++ oop", "c++ by harry", "learn c++"]
no = ["nothing", "no", "not now", "none"]


playlists = {
    "python": "https://youtube.com/playlist?list=PLu0W_9lII9agwh1XjRt242xIpHhPT2llg&si=CdJWRYZnQPT4QVY4",
    "java": "https://youtube.com/playlist?list=PLCZo59YnSsMbv7HsunQBRF072UwhD9y8-&si=jXpiqTDKIBU9cJIq",
    "cpp": "https://youtube.com/playlist?list=PLu0W_9lII9agpFUAlPFe_VNSlXW5uE0YL&si=ZF3EB8GQ0e4l1KG4",
    "nothing": "https://youtu.be/jTcbNZnzXQA?si=z0sCXBWfwxdxIZGE"
}

for word in python_yt:
    if word in to_learn:
        mood = "python"

for word in java_yt:
    if word in to_learn:
        mood = "java"

for word in cpp_yt:
    if word in to_learn:
        mood = "cpp"

for word in no:
    if word in to_learn:
        mood = "nothing"

if mood == "python":
    print("play python playlist")
    webbrowser.open(playlists["python"])

elif mood == "java":
    print("play java playlist")
    webbrowser.open(playlists["java"])

elif mood == "cpp":
    print("play cpp playlist")
    webbrowser.open(playlists["cpp"])
    

else:
    print("play music")
    webbrowser.open(playlists["nothing"])