import json
import argparse
import sys
from pathlib import Path

def convert_ipynb_to_py(notebook_path, output_path=None):
    """
    Convert Jupyter Notebook (.ipynb) to Python script (.py)
    
    Args:
        notebook_path: Path to the .ipynb file
        output_path: Path for the output .py file (optional)
    """
    
    # Load notebook
    notebook_path = Path(notebook_path)
    
    if not notebook_path.exists():
        print(f"❌ Error: File '{notebook_path}' not found")
        return False
    
    if not notebook_path.suffix == '.ipynb':
        print(f"❌ Error: File must be a .ipynb file, got {notebook_path.suffix}")
        return False
    
    try:
        with open(notebook_path, 'r', encoding='utf-8') as f:
            notebook = json.load(f)
    except json.JSONDecodeError as e:
        print(f"❌ Error: Invalid JSON in notebook - {e}")
        return False
    
    # Set output path
    if output_path is None:
        output_path = notebook_path.with_suffix('.py')
    else:
        output_path = Path(output_path)
    
    # Extract cells
    cells = notebook.get('cells', [])
    
    python_code = []
    
    for i, cell in enumerate(cells):
        cell_type = cell.get('cell_type', '')
        source = cell.get('source', [])
        
        # Join source lines
        if isinstance(source, list):
            source_text = ''.join(source)
        else:
            source_text = source
        
        if cell_type == 'code':
            # Add code cells
            python_code.append(source_text)
            python_code.append('\n')
        
        elif cell_type == 'markdown':
            # Convert markdown to comments
            if source_text.strip():
                comment_lines = ['# ' + line if line.strip() else '#' 
                               for line in source_text.split('\n')]
                python_code.append('\n'.join(comment_lines))
                python_code.append('\n')
    
    # Write to file
    try:
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(''.join(python_code))
        
        print(f"✓ Successfully converted!")
        print(f"  Input:  {notebook_path}")
        print(f"  Output: {output_path}")
        return True
    
    except IOError as e:
        print(f"❌ Error writing file: {e}")
        return False

def main():
    parser = argparse.ArgumentParser(
        description='Convert Jupyter Notebook (.ipynb) to Python script (.py)',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  python ipynb_to_py_converter.py finetuning.ipynb
  python ipynb_to_py_converter.py finetuning.ipynb -o finetuning_script.py
  python ipynb_to_py_converter.py *.ipynb  # Convert all notebooks
        '''
    )
    
    parser.add_argument('notebook', nargs='+', help='Path to .ipynb file(s)')
    parser.add_argument('-o', '--output', help='Output .py file path')
    
    args = parser.parse_args()
    
    # Handle multiple files
    if len(args.notebook) > 1 and args.output:
        print("❌ Error: Cannot use -o with multiple input files")
        sys.exit(1)
    
    success_count = 0
    for notebook in args.notebook:
        if convert_ipynb_to_py(notebook, args.output):
            success_count += 1
    
    if success_count == 0:
        sys.exit(1)

if __name__ == '__main__':
    main()