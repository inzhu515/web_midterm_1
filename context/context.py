import os
import sys

# Define Python-specific file types for each mode
python_project_file_types = {
    # 0: "all" relevant project files
    0: [
        '.py', '.pyw', '.ipynb', '.toml', '.txt', '.ini', '.cfg', '.yaml', '.yml', 'setup.py',
        '.json', '.csv', '.xml', '.db', '.sqlite', '.sqlite3', '.parquet', '.md', '.rst',
        '.html', '.css', '.js', '.j2', '.jinja', '.jinja2', '.po', '.mo', '.pyx'
    ],

    # 1: "source code only and project settings (packages)"
    1: ['.py', '.pyw', '.ipynb', '.toml', '.txt', '.ini', '.cfg', '.yaml', '.yml', 'setup.py'],

    # 2: "resource files and source code with project settings (packages)"
    2: [
        '.py', '.pyw', '.ipynb', '.toml', '.txt', '.ini', '.cfg', '.yaml', '.yml', 'setup.py',
        '.json', '.csv', '.xml', '.db', '.sqlite', '.sqlite3', '.parquet', '.md', '.rst',
        '.html', '.css', '.js', '.j2', '.jinja', '.jinja2', '.po', '.mo', '.pyx'
    ],

    # 3: "project settings (packages) only"
    3: ['.toml', '.txt', '.ini', '.cfg', '.yaml', '.yml', 'setup.py']
}

# Define common directories/files to exclude
COMMON_EXCLUDES = {
    '.git', '.venv', 'venv', '.env', 'env', '__pycache__',
    '.pytest_cache', '.mypy_cache', 'build', 'dist', '.egg-info',
    '.tox', '.nox', '.idea', '.vscode', 'node_modules', 'site-packages',
    '*.pyc', '*.pyo', '*.log', 'prev', '.prev',
    'context'
}


def create_structured_prompt(
        project_path: str,
        mode: int,
        output_file_base_name: str = 'prompt'):
    '''
    Creates a structured prompt for an AI assistant, optimized for readability and efficiency,
    adapted for Python projects. (Less verbose output)
    '''

    def write_file_content(outfile, file_path: str, relative_path: str):
        '''helper function to write file content with error handling'''
        file_ext = os.path.splitext(file_path)[1].lower()
        file_type = file_ext[1:] if file_ext else 'text'

        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as infile:
                content = infile.read()
                outfile.write(f'+ `{relative_path}`\n')
                # Size check remains, but console output is optional or removed
                if len(content) > 1_000_000:
                    outfile.write(
                        f'```\n[ !  ] Content skipped: File exceeds size limit (>1MB)\n```\n\n')
                    # Keep this print as it indicates data loss in the prompt
                    print(
                        f'[ i  ] skipped content for large file {relative_path}')
                else:
                    outfile.write(f'```{file_type}\n{content}\n```\n\n')
        except Exception as e:
            outfile.write(f'+ `{relative_path}`\n')
            outfile.write(f'```\n[ !  ] error reading file >> {e}\n```\n\n')
            # Keep error prints for debugging
            print(f'[ !  ] error processing file {file_path} >> {e}')

    if not os.path.isdir(project_path):
        raise FileNotFoundError(
            f'[ !  ] project path not found or is not a directory: {project_path}')

    project_name = os.path.basename(project_path)

    # efficient output file handling
    out_dir = os.path.join(os.path.dirname(__file__) or '.', 'out')
    os.makedirs(out_dir, exist_ok=True)
    output_file_path = None
    for i in range(1000):
        potential_path = os.path.join(
            out_dir, f'{output_file_base_name}_{i}.txt')
        if not os.path.exists(potential_path):
            output_file_path = potential_path
            break
    if output_file_path is None:
        raise OverflowError(
            f"[ ! ] Could not find an available output file name (tried up to {output_file_base_name}_999.txt)")

    # remove this output message
    # print(f'[ i  ] writing output to: {output_file_path}')

    with open(output_file_path, 'w', encoding='utf-8') as outfile:
        # Standard header
        outfile.write(
            '- analyze project files...\n+ <YOUR_QUERY_HERE>\n"""\n<YOUR_INSTRUCTIONS_HERE>\n"""\n\n- project structure and context...\n')

        if 0 <= mode <= 3:
            target_extensions = python_project_file_types[mode]
            target_filenames = {
                f for f in target_extensions if not f.startswith('.')}
            target_extensions_only = {
                ext for ext in target_extensions if ext.startswith('.')}

            # Removed verbose print statements about scanning details

            for root, dirs, files in os.walk(project_path, topdown=True):
                dirs[:] = [d for d in dirs if d not in COMMON_EXCLUDES]

                for file in files:
                    if file in COMMON_EXCLUDES:
                        continue
                    _, file_ext = os.path.splitext(file)
                    if file in target_filenames or file_ext.lower() in target_extensions_only:
                        if any(
                            excluded_part in root.split(
                                os.sep) for excluded_part in COMMON_EXCLUDES if excluded_part not in target_filenames and not excluded_part.startswith('*')):
                            continue

                        file_path = os.path.join(root, file)
                        relative_path = os.path.relpath(
                            file_path, project_path)
                        write_file_content(outfile, file_path, relative_path)

        elif mode == 4:
            # Removed verbose print statement about structure generation
            outfile.write(f'+ project structure: {project_name}\n')
            outfile.write('```\n')

            for root, dirs, files in os.walk(project_path, topdown=True):
                dirs[:] = [d for d in dirs if d not in COMMON_EXCLUDES]
                files = [
                    f for f in files if f not in COMMON_EXCLUDES and not f.endswith(
                        ('.pyc', '.pyo', '.log'))]

                relative_root = os.path.relpath(root, project_path)
                if relative_root == '.':
                    level = 0
                else:
                    level = relative_root.count(os.sep) + 1
                    outfile.write(
                        f"{'    ' * level}+ {os.path.basename(root)}/\n")

                indent = '    ' * (level + 1)
                for f in sorted(files):
                    outfile.write(f"{indent}- {f}\n")

            outfile.write('\n```\n')

        else:
            print(
                f"[ ! ] Invalid mode '{mode}' passed to create_structured_prompt.")


def main():
    '''
    Main function, adapted for Python project context. (Less verbose)
    '''
    config_file_path = os.path.join(
        os.path.dirname(__file__) or '.', 'config.cfg')
    project_path = None

    # Config file loading logic remains, prints only on error or if path is
    # invalid
    if os.path.exists(config_file_path):
        try:
            with open(config_file_path, 'r', encoding='utf-8') as cfg_file:
                project_path = cfg_file.readline().strip()
                if not project_path or not os.path.isdir(project_path):
                    if project_path:
                        print(
                            f'[ !  ] project path in config.cfg not valid or not a directory: {project_path}')
                    project_path = None

                # previous path confirmation

                project_path_use = input('[ ?  ] use previous path >> ')

                if project_path_use in ['n', '0', 'no']:
                    project_path = None
                else:
                    print('[ i  ] using previous path')
                    pass

        except Exception as e:
            print(f'[ !  ] error reading config.cfg >> {e}')
            project_path = None

    # Ask user for path if needed
    if project_path is None:
        while True:
            try:
                project_path = input('[ ?  ] enter project path >> ').strip()
                if os.path.isdir(project_path):
                    # Save valid path back to config (optional, keep print for
                    # confirmation)
                    try:
                        with open(config_file_path, 'w', encoding='utf-8') as cfg_file:
                            cfg_file.write(project_path)
                        # Keep this confirmation print
                        print(f"[ i  ] saved valid path to {config_file_path}")
                    except Exception as e:
                        print(f"[ ! ] could not save path to config file: {e}")
                    break
                else:
                    print(
                        f'[ !  ] invalid path or not a directory: {project_path}')
                    project_path = None
            except KeyboardInterrupt:
                print("\n[ i  ] user interrupted path input. exiting.")
                sys.exit(0)

    try:
        # Concise mode selection menu
        mode_input = input(
            '[ i  ] select work mode...\n'
            '\t-> 0 - scan all\n'
            '\t-> 1 - scan source & settings\n'
            '\t-> 2 - scan resources, source & settings\n'  # Kept slightly descriptive
            '\t-> 3 - scan settings only\n'
            '\t-> 4 - project structure\n\n'
            '[ ?  ] enter mode (0-4) >> '
        ).strip()
        mode = int(mode_input)

        if not 0 <= mode <= 4:
            raise ValueError('[ !  ] invalid work mode selected.')

        create_structured_prompt(project_path, mode)
        # Keep final success message
        print('[ v  ] prompt created successfully')

    except (FileNotFoundError, ValueError, OverflowError) as e:
        print(f'[ ! ] error: {e}')
    except KeyboardInterrupt:
        print("\n[ i  ] operation cancelled by user.")
    except Exception as e:
        print(f'[ ! ] an unexpected error occurred: {e}')


if __name__ == '__main__':
    main()
