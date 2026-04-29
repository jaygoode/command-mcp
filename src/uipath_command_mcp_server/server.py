from mcp.server.fastmcp import FastMCP
from typing import List
import os
from openpyxl import Workbook, load_workbook
from datetime import datetime

mcp = FastMCP("uipath-mcp-server")
STATE = {"cwd": os.getcwd()}
# ---------------------------
# BASIC TOOL
# ---------------------------

@mcp.tool(description="Greets a user by name and returns a welcome message.")
def hello(name: str) -> str:
    return f"Hello {name}"


# ---------------------------
# FILE SYSTEM TOOLS
# ---------------------------

@mcp.tool(description="List all files and folders in a given directory path.")
def list_directory(path: str) -> List[str]:
    return os.listdir(path)


@mcp.tool(description="Read the contents of a text file and return it as a string.")
def read_file(path: str) -> str:
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


@mcp.tool(description="Write text content to a file. Overwrites if file already exists.")
def write_file(path: str, content: str) -> str:
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    return "File written successfully"


# ---------------------------
# EXCEL TOOLS
# ---------------------------

@mcp.tool(description="Create a new Excel file with a single sheet.")
def create_excel_file(path: str, sheet_name: str) -> str:
    wb = Workbook()
    ws = wb.active
    ws.title = sheet_name
    wb.save(path)
    return "Excel file created"


@mcp.tool(description="Write a value into a specific Excel cell.")
def write_excel_cell(path: str, sheet_name: str, cell: str, value: str) -> str:
    wb = load_workbook(path)
    ws = wb[sheet_name]
    ws[cell] = value
    wb.save(path)
    return "Cell updated"


@mcp.tool(description="Read a value from a specific Excel cell.")
def read_excel_cell(path: str, sheet_name: str, cell: str) -> str:
    wb = load_workbook(path)
    ws = wb[sheet_name]
    value = ws[cell].value
    return str(value) if value is not None else ""


# ---------------------------
# SIMPLE UTILITY TOOLS
# ---------------------------

@mcp.tool(description="Add two numbers and return the result.")
def add_numbers(a: int, b: int) -> int:
    return a + b


@mcp.tool(description="Return the current working directory of the server.")
def get_cwd() -> str:
    return os.getcwd()

@mcp.tool(description="List files and folders in a directory with basic metadata.")
def list_directory(path: str) -> list[str]:
    items = []
    for name in os.listdir(path):
        full_path = os.path.join(path, name)
        is_dir = os.path.isdir(full_path)
        size = os.path.getsize(full_path) if not is_dir else 0
        items.append(f"{'[DIR]' if is_dir else '[FILE]'} {name} ({size} bytes)")
    return items

@mcp.tool(description="List directory contents using the current MCP working directory.")
def list_current_directory() -> list[str]:
    path = STATE["cwd"]
    return os.listdir(path)

@mcp.tool(description="Read a text file from a full path.")
def read_file(path: str) -> str:
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        return f"Error reading file: {str(e)}"

# ---------------------------
# ENTRYPOINT
# ---------------------------

def main():
    mcp.run()


if __name__ == "__main__":
    main()