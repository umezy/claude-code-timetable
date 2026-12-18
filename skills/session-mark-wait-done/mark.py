# session-mark-wait-done 用: いまのセッション名の頭の印を付け替えた名前を出す。
# 引数なし: ⏸️（ウェイト）と ✅（ダン）の両方の名前を 1 行ずつ出す。w・d: その印の名前だけを 1 行で出す。
# 名前はデスクトップアプリの保存ファイルから読む（get_session を呼ぶ往復を省くため）。
# 保存ファイルの場所は Windows（%APPDATA%\Claude\claude-code-sessions）で確かめた物。
# 見つからないとき（Windows 以外など）は、Claude に get_session で取り直すよう 1 行を出す。
# 頭の印だけを付け替えるので、時間割のネストの番号（`⏸️9. 件名` の `9. `）は残る。
import glob, json, os, sys

MARKS = {"w": ("ウェイト", "⏸️"), "d": ("ダン", "✅")}
OLD = ("⏸️", "⏸", "️", "✅")  # 付け替える前に外す印（️ は絵文字の異体字セレクタ）
sys.stdout.reconfigure(encoding="utf-8")
keys = [sys.argv[1]] if len(sys.argv) > 1 and sys.argv[1] in MARKS else ["w", "d"]
sid = os.environ.get("CLAUDE_CODE_HOST_SESSION_ID", "")
appdata = os.environ.get("APPDATA", "")
hits = glob.glob(os.path.join(appdata, "Claude", "claude-code-sessions", "*", "*", sid + ".json")) if sid and appdata else []
try:
    title = json.load(open(hits[0], encoding="utf-8"))["title"]
except Exception:
    print("（読めなかった。get_session の self で今の名前を取り、頭の ⏸・✅ を外して、ウェイトなら ⏸️、ダンなら ✅ を付けた名前を使う）")
    sys.exit()
changed = True
while changed:
    changed = False
    for m in OLD:
        if title.startswith(m):
            title = title[len(m):]
            changed = True
for k in keys:
    word, mark = MARKS[k]
    print(mark + title if len(keys) == 1 else f"{word}（{mark}）: {mark}{title}")
