import re
from collections import Counter

posts = [
    "Excited for #BigData and #ApacheSpark workshop at #BIET!",
    "Practicing #Hadoop, #HDFS, and #BigData pipelines in #Linux.",
    "Exploring #MongoDB and #NoSQL schemas for #BigData analytics.",
    "Late night coding with #Python and #ApacheSpark for #BDA lab!",
    "Trending topics today: #BigData #CloudComputing #Linux #AI"
]

hashtag_pattern = re.compile(r"#[A-Za-z0-9_]+")

# Map phase: emit (hashtag_lower, 1)
mapped = []
for post in posts:
    tags = hashtag_pattern.findall(post)
    for tag in tags:
        mapped.append((tag.lower(), 1))

# Reduce phase: sum counts per hashtag
counts = Counter()
for key, val in mapped:
    counts[key] += val

sorted_counts = sorted(counts.items(), key=lambda x: (-x[1], x[0]))

print("=== Social Media Hashtag Analysis (MapReduce Simulation) ===")
for tag, total in sorted_counts:
    print(f"{tag:<20} {total}")

with open("hashtag_counts.txt", "w") as f:
    for tag, total in sorted_counts:
        f.write(f"{tag}\t{total}\n")

print(f"\nTotal posts analyzed: {len(posts)}")
print(f"Unique hashtags found: {len(sorted_counts)}")
print("Saved results to hashtag_counts.txt")
print("Chapter 4 (Social Media Hashtag Analysis) completed successfully!")
