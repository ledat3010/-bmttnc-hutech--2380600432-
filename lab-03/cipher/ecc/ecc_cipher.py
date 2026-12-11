import os
import ecdsa

KEY_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'keys')
os.makedirs(KEY_DIR, exist_ok=True)
PRIVATE_KEY_PATH = os.path.join(KEY_DIR, 'privateKey.pem')
PUBLIC_KEY_PATH = os.path.join(KEY_DIR, 'publicKey.pem')


class ECCCipher:
    def __init__(self):
        pass

    def generate_keys(self):
        sk = ecdsa.SigningKey.generate()   # Tạo khóa riêng tư
        vk = sk.get_verifying_key()        # Lấy khóa công khai từ khóa riêng tư

        with open(PRIVATE_KEY_PATH, 'wb') as p:
            p.write(sk.to_pem())

        with open(PUBLIC_KEY_PATH, 'wb') as p:
            p.write(vk.to_pem())

    def load_keys(self):
        with open(PRIVATE_KEY_PATH, 'rb') as p:
            sk = ecdsa.SigningKey.from_pem(p.read())

        with open(PUBLIC_KEY_PATH, 'rb') as p:
            vk = ecdsa.VerifyingKey.from_pem(p.read())

        return sk, vk

    def sign(self, message, key):
        # Ký dữ liệu bằng khóa riêng tư
        return key.sign(message.encode('utf-8'))

    def verify(self, message, signature, key):
        _, vk = self.load_keys()
        try:
            return vk.verify(signature, message.encode('utf-8'))
        except ecdsa.BadSignatureError:
            return False
