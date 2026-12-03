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
        
        rows = len(board)
        cols = len(board[0])

        result = []
        def dfs(r, c, parent):
            letter = board[r][c]
            if letter not in parent.children:
                return
            
            node = parent.children[letter]
           
            if node.word:
                result.append(node.word)
               
                node.word = None
            board[r][c] = '#' 
            for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
                nr = r + dr
                nc = c + dc
                if (0 <= nr < rows and
                    0 <= nc < cols and
                    board[nr][nc] != '#'):
                    dfs(nr, nc, node)
            
            
            board[r][c] = letter
            if not node.children and node.word is None:
                del parent.children[letter]
        
        for i in range(rows):
            for j in range(cols):
                dfs(i, j, root)

        return result