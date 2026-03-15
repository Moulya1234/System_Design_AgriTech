import hashlib

def generate_md5(text: str) -> str:
	"""Return the MD5 hex digest for the given text."""
	return hashlib.md5(text.encode()).hexdigest()


if __name__ == "__main__":
	text = input("Enter text to hash: ")
	print("MD5 Hash:", generate_md5(text))