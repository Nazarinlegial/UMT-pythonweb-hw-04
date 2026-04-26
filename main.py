import asyncio
import argparse
import logging
from pathlib import Path
import shutil

logging.basicConfig(
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Асинхронне сортування файлів за розширеннями."
    )
    parser.add_argument(
        "source",
        type=str,
        help="Шлях до вихідної папки (source folder)",
    )
    parser.add_argument(
        "output",
        type=str,
        help="Шлях до цільової папки (output folder)",
    )
    args = parser.parse_args()

    source = Path(args.source)
    if not source.exists():
        parser.error(f"Вихідна папка не існує: {source}")
    if not source.is_dir():
        parser.error(f"Шлях не є директорією: {source}")

    return args


async def copy_file(src_path: Path, output_dir: Path) -> None:
    ext = src_path.suffix.lower().lstrip(".")
    if not ext:
        ext = "no_extension"

    dest_dir = output_dir / ext
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest_path = dest_dir / src_path.name

    try:
        loop = asyncio.get_running_loop()
        await loop.run_in_executor(None, shutil.copy2, src_path, dest_path)
        print(f"Copied: {src_path.name} -> {ext}/")
    except Exception:
        logger.error("Помилка копіювання %s -> %s", src_path, dest_path)


async def read_folder(source_dir: Path, output_dir: Path) -> None:
    async with asyncio.TaskGroup() as tg:
        for item in source_dir.rglob("*"):
            if item.is_file():
                tg.create_task(copy_file(item, output_dir))


async def main() -> None:
    args = parse_args()
    source = Path(args.source).resolve()
    output = Path(args.output).resolve()

    output.mkdir(parents=True, exist_ok=True)

    print(f"Source: {source}")
    print(f"Output: {output}")
    print("Sorting files...\n")

    try:
        await read_folder(source, output)
    except ExceptionGroup as eg:
        for error in eg.exceptions:
            logger.error("Групова помилка: %s", error)
    except Exception:
        logger.exception("Невідома помилка під час обробки")

    print("\nDone.")


if __name__ == "__main__":
    asyncio.run(main())
