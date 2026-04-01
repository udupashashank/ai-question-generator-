import re

# Sample line from backend output
sample_q = "Q.01 | a | Explain the fundamental concepts and principles of Module 1  | L2  | 07"
sample_cont = "     | b | Apply Module 1 concepts to solve real-world problems        | L3  | 08"
sample_or = "OR"

# Test regex patterns
pipeMatch_pattern = r"^Q\.(\d+)\s*\|\s*([abc])\s*\|\s*(.+?)\s*\|\s*(L\d+)\s*\|\s*(\d+)$"
contPipeMatch_pattern = r"^\s*\|\s*([abc])\s*\|\s*(.+?)\s*\|\s*(L\d+)\s*\|\s*(\d+)$"
or_pattern = r"^OR$"

print("Testing regex patterns:")
print(f"Sample Q line: {repr(sample_q)}")
m1 = re.match(pipeMatch_pattern, sample_q, re.IGNORECASE)
print(f"pipeMatch: {m1 is not None}")
if m1:
    print(f"  Groups: Q#{m1.group(1)}, Part:{m1.group(2)}, Q-text:{m1.group(3)[:30]}..., Bloom:{m1.group(4)}, Marks:{m1.group(5)}")

print(f"\nSample CONT line: {repr(sample_cont)}")
m2 = re.match(contPipeMatch_pattern, sample_cont, re.IGNORECASE)
print(f"contPipeMatch: {m2 is not None}")
if m2:
    print(f"  Groups: Part:{m2.group(1)}, Q-text:{m2.group(2)[:30]}..., Bloom:{m2.group(3)}, Marks:{m2.group(4)}")

print(f"\nSample OR line: {repr(sample_or)}")
m3 = re.match(or_pattern, sample_or, re.IGNORECASE)
print(f"OR match: {m3 is not None}")
