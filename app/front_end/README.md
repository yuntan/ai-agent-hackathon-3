# データ分析アプリ

CSVファイルをアップロードして、AIによるデータ分析を実行するReactアプリケーションです。

## 機能

- CSVファイルのアップロード（最大50MB）
- 分析内容のプロンプト入力
- Google Cloud Functions APIとの連携
- 分析結果URLの表示
- レスポンシブデザイン
- ローディング状態の表示
- エラーハンドリング

## API設定

### 環境変数の設定

1. プロジェクトルートに `.env` ファイルを作成
2. Google Cloud Functions のAPIエンドポイントを設定：

```env
REACT_APP_API_ENDPOINT=https://your-region-your-project.cloudfunctions.net/analyze-data
```

### API仕様

**エンドポイント:** `POST /api/analyze`

**リクエスト:**
- `csvFile`: CSVファイル（multipart/form-data）
- `prompt`: 分析内容のテキスト（string）

**レスポンス:**
```json
{
  "url": "https://analysis-result-website.com/result-id"
}
```

## セットアップ

### 必要な環境
- Node.js 14.0.0以上
- npm 6.0.0以上

## Available Scripts

In the project directory, you can run:

### `npm start`

Runs the app in the development mode.\
Open [http://localhost:3000](http://localhost:3000) to view it in the browser.

The page will reload if you make edits.\
You will also see any lint errors in the console.

### `npm test`

Launches the test runner in the interactive watch mode.\
See the section about [running tests](https://facebook.github.io/create-react-app/docs/running-tests) for more information.

### `npm run build`

Builds the app for production to the `build` folder.\
It correctly bundles React in production mode and optimizes the build for the best performance.

The build is minified and the filenames include the hashes.\
Your app is ready to be deployed!

See the section about [deployment](https://facebook.github.io/create-react-app/docs/deployment) for more information.

### `npm run eject`

**Note: this is a one-way operation. Once you `eject`, you can’t go back!**

If you aren’t satisfied with the build tool and configuration choices, you can `eject` at any time. This command will remove the single build dependency from your project.

Instead, it will copy all the configuration files and the transitive dependencies (webpack, Babel, ESLint, etc) right into your project so you have full control over them. All of the commands except `eject` will still work, but they will point to the copied scripts so you can tweak them. At this point you’re on your own.

You don't have to ever use `eject`. The curated feature set is suitable for small and middle deployments, and you shouldn't feel obligated to use this feature. However we understand that this tool wouldn't be useful if you couldn't customize it when you are ready for it.

## デプロイ

### Firebase Hosting でのデプロイ

#### 初回のみ必要な設定

1. Firebase CLI をインストールし、ログイン：
   ```bash
   npm install -g firebase-tools
   firebase login
   ```

2. プロジェクトを初期化：
   ```bash
   firebase init hosting
   ```
   - Public directory: `build`
   - Single-page app: `Yes`

#### 毎回のデプロイ作業

```bash
npm run build
firebase deploy
```

### 注意事項

- デプロイ前に必ず `.env` ファイルで `REACT_APP_API_ENDPOINT` が設定されていることを確認してください
- CORS設定がバックエンドAPI側で適切に設定されていることを確認してください

## Learn More

You can learn more in the [Create React App documentation](https://facebook.github.io/create-react-app/docs/getting-started).

To learn React, check out the [React documentation](https://reactjs.org/).
