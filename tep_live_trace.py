"""TEP live Python tracing. JSONL per process; stdout remains protocol-only."""
import datetime, json, linecache, os, sys, threading, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def install(directory, scope='project', console='all'):
    directory = Path(directory).resolve()
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / f'trace-{os.getpid()}-{time.time_ns()}.jsonl'
    stream = path.open('a', encoding='utf-8', buffering=1)
    lock = threading.RLock()
    seq = 0
    def represent(value):
        try: return repr(value)
        except Exception as exc: return f'<repr unavailable: {type(exc).__name__}>'
    def emit(event, **fields):
        nonlocal seq
        with lock:
            seq += 1
            record = dict(seq=seq, pid=os.getpid(), thread=threading.get_ident(), time=datetime.datetime.now().astimezone().isoformat(), event=event, **fields)
            text = json.dumps(record, ensure_ascii=True)
            stream.write(text+'\n'); stream.flush()
            if console == 'all' or (console == 'summary' and event in ('SESSION','TASK_START','TASK_RESULT','PROGRESS','ENQUEUE','STOP','WORKER_START','WORKER_RESULT')):
                print(text, file=sys.stderr, flush=True)
    def trace(frame, event, arg):
        filename = frame.f_code.co_filename
        if filename == __file__: return None
        if scope == 'project' and not filename.startswith(str(ROOT)+os.sep): return None
        fields = dict(file=filename, line=frame.f_lineno, function=frame.f_code.co_name, source=linecache.getline(filename,frame.f_lineno).rstrip(), locals={k:represent(v) for k,v in frame.f_locals.items()})
        if event in ('return','exception'): fields['value']=represent(arg)
        emit(event, **fields)
        return trace
    emit('SESSION', scope=scope, console=console, journal=str(path))
    sys.settrace(trace); threading.settrace(trace)
    return emit
