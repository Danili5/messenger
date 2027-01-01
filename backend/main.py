from fastapi import FastAPI


application = FastAPI()

@application.get("/")
def root(git ) -> str:
    return "root"