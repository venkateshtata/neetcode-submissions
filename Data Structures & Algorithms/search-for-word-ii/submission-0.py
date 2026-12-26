class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = None 


class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:

        root = TrieNode()
        for word in words:
            node = root
            for ch in word:
                if ch not in node.children:
                    node.children[ch] = TrieNode()
                node = node.children[ch]
            node.word = word

        rows, cols = len(board), len(board[0])
        result = []

        def dfs(r, c, node):
            if r<0 or r>=rows or c<0 or c>=cols:
                return

            ch = board[r][c]
            if ch not in node.children:
                return

            child = node.children[ch]

            if child.word:
                result.append(child.word)
                child.word = None
            
            board[r][c] = "#"

            dfs(r+1, c, child)
            dfs(r-1, c, child)
            dfs(r, c+1, child)
            dfs(r, c-1, child)

            board[r][c] = ch

            if not child.children:
                del node.children[ch]

        
        for r in range(rows):
            for c in range(cols):
                dfs(r, c, root)

        return result



        