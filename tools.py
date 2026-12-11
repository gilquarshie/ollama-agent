from datetime import date

def save_wins(wins: list[str]) -> str:
    """Save the user's wins for today to a file.

    Args:
        wins: List of things the user accomplished today

    Returns:
        Confirmation message
    """
    # today's date
    today = date.today()

    # Writting each win on its own line
    with open('wins.txt','a') as f:
        f.write(f"{today}\n")
        for win in wins:
            f.write(f"-{win}\n")
        return f"saved {len(wins)} wins"
    
if __name__ == '__main__':
    print (save_wins(["Finished BTC 771", "Got 40/40 on Quiz 5"]))