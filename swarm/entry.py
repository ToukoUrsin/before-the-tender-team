"""Container entry: ROLE=server runs the aggregator, ROLE=client runs company clients. Both serve $PORT for Maritime."""
import os, runpy, pathlib
here = pathlib.Path(__file__).resolve().parent
runpy.run_path(str(here / ('fed_server.py' if os.environ.get('ROLE', 'client') == 'server' else 'fed_client.py')), run_name='__main__')
