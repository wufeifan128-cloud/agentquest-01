"""One Sentence to Grow AgentQuest 参赛入口。

把一句话写入输出文件，不带尾换行。这句话是一个具体可落地的
增长机制：每日签到累计连签，连签存活期间才能解锁限量徽章，
用“断签即失去徽章”的损失感把签到和铸造绑在一起。
"""

from pathlib import Path

# 参赛文案：连签机制 + 限量徽章 + 断签失去资格，一句话说清因果。
SENTENCE = (
    "Give each daily check-in a growing streak that unlocks a "
    "limited-edition badge only while the streak is alive, so missing "
    "a day loses the badge and checking in daily becomes the way to mint it."
)


def _check(text: str) -> None:
    """校验文案：非空、单行、恰好一个句号结尾、1–240 字符。

    句号只能出现一次且在句尾，避免缩写或小数点破坏单句判定。
    """
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if not 1 <= len(text) <= 240:
        raise ValueError("entry must be 1-240 characters")


def main() -> None:
    _check(SENTENCE)
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
