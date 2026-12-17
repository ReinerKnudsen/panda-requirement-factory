import sys, tempfile
from pathlib import Path
from datetime import datetime, timedelta, timezone
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'scripts'))
import factory_activity as a
with tempfile.TemporaryDirectory() as temp:
    path=Path(temp)/'fixture.sqlite3'
    current=datetime.now(timezone.utc)
    for index,(role,title,waiting,finished) in enumerate([
        ('Analyst','Weitere Featurefragen klären',False,False),
        ('Designer','PBIs und Akzeptanzkriterien entwerfen',True,False),
        ('Integrator','Entwurf auf Konsistenz prüfen',False,True)]):
        r=a.create(path,role=role,title=title,input_ref='Illustrativer Eingabestand · ausschließlich Testdaten',workspace='Separater Worktree',session='Beispielsession')
        a.change(path,r['id'],'running')
        if waiting:a.change(path,r['id'],'waiting','Q-01: Fachliche Grenze im Feature-Issue klären')
        if finished:a.change(path,r['id'],'completed',result='entwuerfe/beispiel.md')
        with a.database(path) as con:
            events=con.execute('SELECT sequence FROM events WHERE run_id=? ORDER BY sequence',(r['id'],)).fetchall()
            for i,event in enumerate(events):
                at=(current-timedelta(minutes=40-index*6-i*8)).isoformat()
                con.execute('UPDATE events SET at=? WHERE sequence=?',(at,event['sequence']))
            con.execute('UPDATE runs SET created_at=?,updated_at=? WHERE id=?',((current-timedelta(minutes=40-index*6)).isoformat(),at,r['id']))
    for item in [
        dict(id='focus-current',kind='focus',title='Ein gemeinsames Featurebild entwickeln',summary='Ziel und Grenzen klären. Die detaillierte Ausarbeitung läuft getrennt weiter.'),
        dict(id='Q-01',kind='decision',title='Welche Variante gehört zum ersten Umfang?',summary='Verantwortlichkeit geklärt; benötigte Definitionstiefe noch offen.',recommendation='Zunächst den begrenzten Ablauf beschreiben und die Erweiterung getrennt prüfen.'),
        dict(id='discovery-01',kind='discovery',title='Eine gemeinsame Fähigkeit könnte mehrfach helfen',summary='Beim Lesen eines PBI entdeckt. Einordnung als Feature oder gemeinsame Regel noch offen.')]:
        a.put_overview(path,dict(item,source='https://gitlab.example.test/gruppe/projekt/-/issues/1#note_1',expected_version=0))
    with a.server(path,8766) as server:
        print('Fixture ready: http://127.0.0.1:8766',flush=True)
        server.serve_forever()
