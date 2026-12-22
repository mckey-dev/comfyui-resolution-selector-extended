# Resolution Selector Extended

ComfyUI標準の **Resolution Selector** と同じ入力・出力・計算式で、
アスペクト比だけを増やしたカスタムノードです。

標準の8種類に加えて、次を選べます。

- 4:5 / 5:4
- 5:7 / 7:5
- 5:8 / 8:5
- 1:2 / 2:1
- 9:21

3:4、4:3、21:9 は標準ノードにも既にあります。

## インストール

1. ComfyUIを終了する
2. この `ComfyUI-ResolutionSelectorExtended` フォルダを
   `ComfyUI/custom_nodes/` の中へコピーする
3. ComfyUIを再起動する
4. ノード検索で **Resolution Selector Extended** を追加する

既存ワークフローの標準ノードは自動では置き換わりません。
必要な場所だけ、このノードへ差し替えて `width` / `height` をつなぎ直してください。

MiniMax H3で使う場合は、標準ノードと同じく `multiple` を **32** にします。

## この方法の利点と注意

- ComfyUI本体を変更しないため、本体アップデートで追加比率が消えにくい
- 標準ノードと共存できる
- このノードを使ったワークフローは、未導入のComfyUIではそのまま開けない

## 標準ノード自体へ追加する方法

既存ワークフローを一切差し替えたくない場合は、
`ComfyUI/comfy_extras/nodes_resolution.py` の `AspectRatio` と
`ASPECT_RATIOS` の両方へ、同じラベルと比率を追加します。
片方だけでは、選択肢に出ないか、実行時にエラーになります。

ただし本体ファイルの直接編集は、ComfyUIのアップデートで上書きされたり、
更新時に競合したりする可能性があります。
