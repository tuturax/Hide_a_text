from pathlib import Path
import shutil
# for iteration
import itertools
# for the progression bar
from tqdm import tqdm

if __name__ == "__main__":

    password = input("Enter your password: ")




    # File to hide
    real_file = Path("text.txt")

    # read the true file to get its length
    real_content = real_file.read_text()
    size = len(real_content)

    # converstion of the password to binary
    binary = ' '.join(format(ord(c), '08b') for c in password)
    binary = binary.replace(" ", "")
    depth = len(binary)

    # Base directory
    base = Path("tree")
    base.mkdir(exist_ok=True)

    import lorem
    # fonction to generate false text of the same size
    def fake_text(n):
        txt = lorem.sentence()[:n-1]
        return txt

    total = 2**depth

    # Start of the loop
    for bits in tqdm(itertools.product("01", repeat=depth), dynamic_ncols=True, total=total):

        path = base.joinpath(*bits)
        path.mkdir(parents=True, exist_ok=True)

        file_path = path / "text.txt"

        bit_string = "".join(bits)

        if bit_string == binary:
            # vrai fichier
            shutil.copy(real_file, file_path)
        else:
            # faux fichier
            file_path.write_text(fake_text(size))