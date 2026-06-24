import tiktoken


def try_encoding():
    tokeniser = tiktoken.get_encoding('gpt2')

    text = (
    "Hello, do you like tea? <|endoftext|> In the sunlit terraces "
    "of someunknownPlace."
    )
    print(text)

    integers = tokeniser.encode(text, allowed_special={"<|endoftext|>"})
    print(integers)

    string = tokeniser.decode(integers)
    print(string)

def main():
    try_encoding()


if __name__ == "__main__":
    main()
