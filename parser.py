import re

class LogParser:
    def __init__(self, file_path):
        self.file_path = file_path

    def parse(self):
        results = []
        try:
            with open(self.file_path, 'r') as f:
                for line in f:
                    match = re.search(r'\[(.*?)\]', line)
                    if match:
                        results.append({'date': match.group(1), 'message': line.strip()})
        except FileNotFoundError:
            pass
        return results
