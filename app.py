from fastapi import FastAPI
app=FastAPI(title='aikre8tive-console')
@app.get('/api/health')
def h(): return {'status':'ok','node':'aikre8tive-console'}
