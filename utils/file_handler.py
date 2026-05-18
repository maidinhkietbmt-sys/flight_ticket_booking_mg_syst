from pathlib import Path


class FileHandler:
    """Utility class for reading and writing text records."""

    @staticmethod
    def read_lines(file_path: str):
        path = Path(file_path)
        if not path.exists():
            return []
        try:
            return [line.strip() for line in path.read_text(encoding='utf-8').splitlines() if line.strip()]
        except OSError as exc:
            raise OSError(f'Could not read file {file_path}: {exc}')

    @staticmethod
    def write_lines(file_path: str, lines):
        path = Path(file_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        try:
            path.write_text('\n'.join(lines) + ('\n' if lines else ''), encoding='utf-8')
        except OSError as exc:
            raise OSError(f'Could not write file {file_path}: {exc}')
