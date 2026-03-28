import unittest
import base64
import os
import tempfile
from dotenv_to_k8s import parse_env_file, generate_k8s_secret

class TestDotEnvToK8s(unittest.TestCase):
    def test_parse_env_file(self):
        with tempfile.NamedTemporaryFile(mode='w', delete=False) as f:
            f.write("FOO=bar\n#comment\nBAZ=\"qux\"")
            temp_name = f.name
            
        data = parse_env_file(temp_name)
        os.remove(temp_name)
        
        self.assertEqual(data["FOO"], "bar")
        self.assertEqual(data["BAZ"], "qux")
        self.assertNotIn("#comment", data)
        self.assertNotIn("comment", data)

    def test_generate_k8s_secret(self):
        data = {"APP_ENV": "production"}
        yaml = generate_k8s_secret("my-secret", "default", data)
        
        self.assertIn("name: my-secret", yaml)
        self.assertIn("namespace: default", yaml)
        
        expected_b64 = base64.b64encode(b"production").decode()
        self.assertIn(f"  APP_ENV: {expected_b64}", yaml)

if __name__ == "__main__":
    unittest.main()
