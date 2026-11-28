from parser import LogParser
import os

def test_parser():
    with open('test.log', 'w') as f:
        f.write('[2023-10-27] Error occurred\n[2023-10-28] Success\n')
    
    parser = LogParser('test.log')
    results = parser.parse()
    
    assert len(results) == 2
    assert results[0]['date'] == '2023-10-27'
    print("Test passed!")

if __name__ == '__main__':
    test_parser()
