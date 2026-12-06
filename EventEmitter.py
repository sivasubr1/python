class EventEmitter:
    def __init__(self):
        self._listeners = []

    def subscribe(self, callback):
        self._listeners.append(callback)


    def emit(self, *args, **kwargs):
        for callback in self._listeners:
            callback(*args, **kwargs)


emitter = EventEmitter()

emitter.subscribe(lambda msg: print(f"List A got: {msg}"))
emitter.subscribe(lambda msg: print(f"List B got: {msg}"))

emitter.emit("some even")
