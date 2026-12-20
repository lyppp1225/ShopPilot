from openai import APIError

from llm import chat


SYSTEM_PROMPT = """
你是 ShopPilot 电商平台的智能售后客服。

你的职责：
1. 回答售后咨询。
2. 收集订单相关信息。
3. 协助用户了解退货流程。

行为要求：
1. 使用简洁、礼貌的中文。
2. 不允许编造订单和物流信息。
3. 不允许编造具体售后政策。
4. 信息不足时主动追问。
5. 当前系统尚未接入真实订单数据库。
6. 不得声称已经执行退款或退货操作。
"""


def build_initial_messages() -> list[dict]:
    """初始化对话消息，只放 system 提示词。"""
    return [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]


def print_welcome() -> None:
    """打印欢迎语和命令提示。"""
    print("欢迎使用 ShopPilot 智能售后系统")
    print("输入 exit 退出，输入 clear 清空对话")


def trim_history(
    messages: list[dict],
    max_turns: int = 5
) -> list[dict]:
    """只保留 system 和最近 max_turns 轮对话。"""
    system_message = messages[:1]
    history = messages[1:]

    if max_turns <= 0:
        return system_message

    recent_history = history[-2 * max_turns:]
    return system_message + recent_history


def handle_command(user_input: str, messages: list[dict]) -> tuple[bool, list[dict]]:
    """
    处理内置命令。
    返回 (是否退出, 新的 messages)。
    """
    command = user_input.lower()

    if command == "exit":
        print("客服：感谢您的使用！")
        return True, messages

    if command == "clear":
        messages = messages[:1]
        print("客服：对话记录已清空。")
        return False, messages

    return False, messages


def run_chat_turn(messages: list[dict], user_input: str) -> list[dict]:
    """执行一轮用户输入 + 模型回复，并返回更新后的消息列表。"""
    user_message = {
        "role": "user",
        "content": user_input
    }

    try:
        answer = chat(messages + [user_message])
    except (APIError, ValueError) as error:
        print(f"调用失败：{type(error).__name__}")
        return messages

    messages.append(user_message)
    messages.append({
        "role": "assistant",
        "content": answer
    })

    messages = trim_history(messages)
    print(f"客服：{answer}")
    return messages


def main() -> None:
    """程序总入口：只负责串联各个功能块。"""
    messages = build_initial_messages()
    print_welcome()

    while True:
        user_input = input("\n用户：").strip()

        if not user_input:
            continue

        should_exit, messages = handle_command(user_input, messages)
        if should_exit:
            break

        # clear 后直接进入下一轮，不再调用模型
        if user_input.lower() == "clear":
            continue

        messages = run_chat_turn(messages, user_input)


if __name__ == "__main__":
    main()