# extract_metadata.py
from antlr4 import FileStream, CommonTokenStream, ParseTreeWalker
from SASLexer import SASLexer
from SASParser import SASParser
from SASListener import SASListener

class MetaCollector(SASListener):
    def __init__(self):
        super().__init__()
        self.librefs = []       # list of (libname, path)
        self.data_steps = []    # list of dataset names
        self.procs = []         # list of (procname, options/body)
        self.includes = []      # list of include file paths

    def enterLibstmt(self, ctx):
        try:
            lib = ctx.ID().getText()
            path = ctx.STRING().getText().strip('"\'')
            self.librefs.append((lib, path))
        except Exception:
            pass

    def enterDatastep(self, ctx):
        try:
            ds = ctx.datasetName().getText()
            self.data_steps.append(ds)
        except Exception:
            pass

    def enterProcstep(self, ctx):
        try:
            procname = ctx.ID().getText()
            opts = ctx.procOptions().getText() if ctx.procOptions() else ""
            # store proc name and trimmed options/body
            self.procs.append((procname, opts.strip()))
        except Exception:
            pass

    def enterIncludestmt(self, ctx):
        try:
            # find STRING token inside includestmt
            if ctx.STRING():
                s = ctx.STRING().getText().strip('"\'')
                self.includes.append(s)
        except Exception:
            pass

def parse_sas_file(file_path, print_tree=False):
    input_stream = FileStream(file_path, encoding='utf-8')
    lexer = SASLexer(input_stream)
    tokens = CommonTokenStream(lexer)
    parser = SASParser(tokens)
    tree = parser.program()

    if print_tree:
        print(tree.toStringTree(recog=parser))

    listener = MetaCollector()
    walker = ParseTreeWalker()
    walker.walk(listener, tree)
    return listener

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python extract_metadata.py <sas_file> [--tree]")
        sys.exit(1)

    sas_file = sys.argv[1]
    show_tree = '--tree' in sys.argv
    collector = parse_sas_file(sas_file, print_tree=show_tree)

    print("=== LIBNAMEs ===")
    for lib, path in collector.librefs:
        print(f"{lib} -> {path}")

    print("\n=== DATA Steps ===")
    for ds in collector.data_steps:
        print(ds)

    print("\n=== PROCs ===")
    for proc, opts in collector.procs:
        print(f"{proc} | options/body: {opts}")

    print("\n=== %INCLUDEs ===")
    for inc in collector.includes:
        print(inc)
