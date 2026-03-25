def verify_range(L: int, R: int, x: int) -> bool:
    return L <= x <= R

def verify_positive_num(x: int):
    return x >= 1

def verify_list_len(l: int, List: list):
    return len(List) == l

class prefix_sum():
    N: int
    delta: list[int]

    def __init__(self, N: int, delta: list = None):
        if not verify_positive_num(N):
            raise Exception()
        self.N = N
        self.delta = [0] * (N + 1)
        if delta != None:
            if not verify_list_len(self.N, delta):
                raise Exception()
            for i in range(N):
                self.delta[i] = delta[i]

    def add_query(self, l: int, r: int, x: int):
        if not verify_range(0, r, l) or not verify_range(l, self.N - 1, r):
            raise Exception()
        self.delta[l] += x
        self.delta[r + 1] -= x

    def calc(self) -> list[int]:
        prefix_sum_list = [0] * (self.N + 1)
        for i in range(self.N):
            prefix_sum_list[i + 1] = prefix_sum_list[i] + self.delta[i]
        return prefix_sum_list
    




CHAR_NUM = 26

def calc_charid(c: str) -> int:
    if len(c) != 1:
        return -1
    return ord(c) - ord("a")

class Trie():
    L: int
    word_list: list[str]
    tree: list[list]
    vertex: list[list]

    def __init__(self, word_list: list):
        L = len(word_list)
        self.word_list = []
        self.tree = [[-1] * CHAR_NUM]
        self.vertex_word = [[]]
        for i in range(L):
            self.add_word(word_list[i])
    
    def add_word(self, word: str):
        S = len(word)
        word_id = len(self.word_list)
        self.word_list.append(word)
        now_vertex = 0
        self.vertex_word[now_vertex].append(word_id)
        for i in range(S):
            char_id = calc_charid(word[i])
            if self.tree[now_vertex][char_id] != -1:
                now_vertex = self.tree[now_vertex][char_id]
            else:
                now_vertex = self.add_vertex(now_vertex, char_id)
            self.vertex_word[now_vertex].append(word_id)
            
    def add_vertex(self, now_vertex: int, char_id: int) -> int:
        new_vertex = len(self.tree)
        self.tree.append([-1] * CHAR_NUM)
        self.vertex_word.append([])
        self.tree[now_vertex][char_id] = new_vertex
        return new_vertex
    
    def search_prefix(self, word: str) -> list[str]:
        S = len(word)
        now_vertex = 0
        for i in range(S):
            char_id = calc_charid(word[i])
            if self.tree[now_vertex][char_id] != -1:
                now_vertex = self.tree[now_vertex][char_id]
            else:
                return []
        search_result = []
        for i in self.vertex_word[now_vertex]:
            search_result.append(self.word_list[i])
        return search_result
    



MOD = 10 ** 9
START_POW = 3

def verify_square_matrix(A: list[list], n: int) -> bool:
    if not verify_list_len(n, A):
        return False
    for i in range(n):
        if not verify_list_len(n, A[i]):
            return False
    return True


def mul_matrix(A: list[list], B: list[list], n: int) -> list[list]:
    if not verify_square_matrix(A, n) or not verify_square_matrix(B, n):
        raise Exception()
    C = []
    for i in range(n):
        C.append([0] * n)
    for i in range(n):
        for j in range(n):
            for k in range(n):
                C[i][j] = (C[i][j] + A[i][k] * B[k][j]) % MOD
    return C 


def pow_matrix(A: list[list], n:int, x: int) -> list[list]:
    if not verify_square_matrix(A, n):
        raise Exception()
    bin_x = bin(x)
    ans = []
    for i in range(n):
        ans.append([0] * n)
    for i in range(n):
        for j in range(n):
            ans[i][j] = A[i][j]
    for i in range(START_POW, len(bin_x)):
        ans = mul_matrix(ans, ans, n)
        if bin_x[i] == "1":
            ans = mul_matrix(A, ans, n)
    return ans