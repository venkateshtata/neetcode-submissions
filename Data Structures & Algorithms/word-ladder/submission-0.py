from collections import defaultdict, deque
from typing import List

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList:
            return 0

        # Group words by pattern, e.g. "ba*" -> ["bat", "bag"]
        groups = defaultdict(list)
        for word in wordList:
            for i in range(len(word)):
                pattern = word[:i] + "*" + word[i + 1:]
                groups[pattern].append(word)

        seen = {beginWord}
        queue = deque([(beginWord, 1)])

        while queue:
            word, count = queue.popleft()
            if word == endWord:
                return count

            for i in range(len(word)):
                pattern = word[:i] + "*" + word[i + 1:]
                for nxt in groups[pattern]:
                    if nxt not in seen:
                        seen.add(nxt)
                        queue.append((nxt, count + 1))
                groups[pattern] = []

        return 0