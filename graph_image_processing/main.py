import ROI as roi
import config as conf
import text_extraction as te
from pathlib import Path

def main():
    DIR = Path(__file__).resolve().parent
    roi.create_roi(str(DIR / 'images' / 'test.png'), str(DIR / 'images' / 'test_out.png'), conf.skin_name_roi)
    res = te.get_text(str(DIR / 'images' / 'test_out.png'))
    print(res)

if __name__ == '__main__':
    main()