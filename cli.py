from agent import ask

def main():
    print("=" * 44)
    print("    AI Business Analyst Agent")
    print("=" * 44)

    data_source = input("\n请输入数据源路径: ").strip()

    print("\n数据已整合，请输入问题.")
    print("输入 'exit' 来退出.\n")

    while True:
        question = input("> ").strip()

        if question.lower() == "exit":
            print("感谢您使用 AI Business Analyst Agent, 再见.")
            break

        if not question:
            continue

        sql, result, insight = ask(question, data_source=data_source)

        print("\n[SQL]")
        print(sql)

        print("\n[Result]")
        if result is not None:
            print(result.to_string(index=False))
        
        print("\n[Insight]")
        print(insight)
        print("\n" + "-" * 44 + "\n")

if __name__ == "__main__":
    main()