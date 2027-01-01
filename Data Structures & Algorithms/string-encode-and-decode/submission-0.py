class Solution:

    def encode(self, strs: List[str]) -> str:
        #["Hi", "World"] turns into 020205HiWorld

        num_words = f"{len(strs):02x}"
        encoded = num_words
        for word in strs:
            encoded += f"{len(word):02x}"
        for word in strs:
            encoded += word
        return encoded

        


    def decode(self, s: str) -> List[str]:
        num_words = int(s[0:2], 16)
        strs = []
        length_seen = 0
        for i in range(num_words):
            len_word = int(s[2*i + 2 : 2*i + 4], 16)
            word = s[
                2 * num_words + 2 + length_seen
                :
                2 * num_words + 2 + length_seen + len_word
            ]
            strs.append(word)
            length_seen += len(word)
        
        return strs
