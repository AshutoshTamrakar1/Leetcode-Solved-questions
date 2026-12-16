# Problem: 535. Encode and Decode TinyURL
# Link: https://leetcode.com/problems/encode-and-decode-tinyurl/
# Difficulty: Medium
# Language: Python3
# Submission: https://leetcode.com/problems/encode-and-decode-tinyurl/submissions/873465363/

class Codec:

    def encode(self, longUrl: str) -> str:
        """Encodes a URL to a shortened URL.
        """
        chars = string.ascii_letters + string.digits
        shortUrl = 'http://tinyurl.com/' + ''.join(random.choice(chars) for i in range(6))
        self.data = {}
        self.data[shortUrl] = longUrl
        return shortUrl
        

    def decode(self, shortUrl: str) -> str:
        """Decodes a shortened URL to its original URL.
        """
        return self.data.get(shortUrl)
        

# Your Codec object will be instantiated and called as such:
# codec = Codec()
# codec.decode(codec.encode(url))
