import nbformat
from pathlib import Path
from deep_translator import GoogleTranslator

SRC_DIR = Path('docs/source/notebooks/mmm')
DST_DIR = Path('docs/source/notebooks/mmm_ko')

translator = GoogleTranslator(source='auto', target='ko')


def translate_markdown(text: str) -> str:
    try:
        return translator.translate(text)
    except Exception:
        return text


def translate_notebook(src_path: Path, dst_path: Path) -> None:
    nb = nbformat.read(src_path, as_version=4)
    for cell in nb.cells:
        if cell.get('cell_type') == 'markdown':
            cell['source'] = translate_markdown(cell['source'])
        cell['execution_count'] = None
        cell['outputs'] = []
    dst_path.parent.mkdir(parents=True, exist_ok=True)
    nbformat.write(nb, dst_path)


def main():
    notebooks = SRC_DIR.glob('*.ipynb')
    for notebook in notebooks:
        dst = DST_DIR / notebook.name.replace('.ipynb', '_ko.ipynb')
        print(f'Translating {notebook} -> {dst}')
        translate_notebook(notebook, dst)


if __name__ == '__main__':
    main()
