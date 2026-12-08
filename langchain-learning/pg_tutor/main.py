from chains import tutor_chain


def main():
    print("AI Programing Tutor")

    while True:
        topic = input("/nEnter a topic: ").strip()

        if topic.lower() == "exit":
            break

        if not topic:
            continue

        level = input("Your level: ").strip()

        print("\n AI Tutor:\n")

        try:
            for chunk in tutor_chain.stream({"topic": topic, "level": level}):
                print(chunk, end="", flush=True)

            print("\n")
        except Exception as err:
            print(f"\nSomething went wrong: {err}")


if __name__ == "__main__":
    main()
