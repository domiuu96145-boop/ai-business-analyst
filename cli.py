from agent import ask

def main():
    print("=" * 44)
    print("    AI Business Analyst Agent")
    print("=" * 44)

    data_source = input("\nEnter data source path: ").strip()

    print("\nData source ready. Start asking questions.")
    print("Type 'exit' to quit.\n")

    while True:
        question = input("> ").strip()

        if question.lower() == "exit":
            print("Thank you for using the AI Business Analyst Agent, goodbye.")
            break

        if not question:
            continue

        sql, result, insight = ask(question, data_source=data_source)

        print("\n[SQL]")
        print(sql)
        print("\n[Result]")
        print(result.to_string(index=False))
        print("\n[Insight]")
        print(insight)
        print("\n" + "-" * 44 + "\n")

if __name__ == "__main__":
    main()