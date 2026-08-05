class Solution:
    def reverseWords(self, s: str) -> str:
        words = []
        word = ''
        s += ' '
        for i in s:
            if i == ' ':
                if word != '':
                    words.append(word)
                    word = ''
            else:
                word += i
        words.reverse()
        return ' '.join(words)