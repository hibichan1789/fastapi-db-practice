# fastAPIのデータベースの練習

## 起動方法
docker compose build --no-cache  
docker compose up  

(swagger)[http://localhost:8000/docs]

## 学んだこと
enumを定義することで、swaggerでの入力がセレクトリストになって入力のミスが防げる  
enumに定義したもの以外がリクエストできた場合に422で弾ける  
- enum定義の例
class Status(str, Enum):　　
    draft = "draft"　　
    published = "published"　　
    cancelled = "cancelled"　　

DTOを定義して、デコレータにresponse_modelを定義することで自動で変換をしてくれる  　
patch処理をするときに,リクエストモデルに対して model_dump(exclude_unset=True)をすることでリクエストモデルで設定しなっかったプロパティを除外することができる  
データの更新は 更新されるもの.sqlmodel_update(更新するものが入ったオブジェクト)でできる

## 所感
githubのプルリクエストは何も考えなくてもできるようになった  
fastAPIのデータベース操作は、単一テーブルならいける気がするので、明日からは複数テーブルのリレーションに対しての処理を学習したい  
