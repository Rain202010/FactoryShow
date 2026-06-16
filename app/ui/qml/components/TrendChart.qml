import QtQuick

Rectangle {
    id: root
    property string title: "重量（kg）"
    property string fieldName: "weight"
    property color lineColor: "#176BF0"
    property bool stateChart: false
    radius: 7
    color: "white"
    border.color: "#D8E4F4"

    Text {
        x: 26
        y: 18
        text: root.title
        color: root.lineColor
        font.pixelSize: 17
        font.bold: true
    }
    Canvas {
        id: canvas
        x: 72
        y: 50
        width: parent.width - 96
        height: parent.height - 72
        antialiasing: true
        onPaint: {
            var ctx = getContext("2d")
            ctx.reset()
            var data = controller.trendData
            var w = width
            var h = height
            ctx.strokeStyle = "#DFE7F3"
            ctx.lineWidth = 1
            for (var gy = 0; gy <= 4; gy++) {
                var py = gy * h / 4
                ctx.beginPath(); ctx.moveTo(0, py); ctx.lineTo(w, py); ctx.stroke()
            }
            for (var gx = 0; gx <= 8; gx++) {
                var px = gx * w / 8
                ctx.beginPath(); ctx.moveTo(px, 0); ctx.lineTo(px, h); ctx.stroke()
            }
            if (!data || data.length === 0) return
            var minV = 999999999
            var maxV = -999999999
            for (var i = 0; i < data.length; i++) {
                var v = Number(data[i][root.fieldName])
                minV = Math.min(minV, v)
                maxV = Math.max(maxV, v)
            }
            if (root.stateChart) { minV = 0; maxV = 1 }
            if (Math.abs(maxV - minV) < 0.01) maxV = minV + 1
            var pad = root.stateChart ? 0 : (maxV - minV) * 0.15
            minV -= pad
            maxV += pad
            ctx.strokeStyle = root.lineColor
            ctx.fillStyle = Qt.rgba(root.lineColor.r, root.lineColor.g, root.lineColor.b, 0.12)
            ctx.lineWidth = 2
            ctx.beginPath()
            for (var j = 0; j < data.length; j++) {
                var x = data.length === 1 ? 0 : j * w / (data.length - 1)
                var value = Number(data[j][root.fieldName])
                var y = h - (value - minV) / (maxV - minV) * h
                if (j === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y)
            }
            ctx.stroke()
            if (!root.stateChart) {
                ctx.lineTo(w, h); ctx.lineTo(0, h); ctx.closePath(); ctx.fill()
            }
            ctx.fillStyle = "#2456A5"
            ctx.font = "12px sans-serif"
            var labelCount = Math.min(6, data.length)
            for (var k = 0; k < labelCount; k++) {
                var idx = Math.round(k * (data.length - 1) / Math.max(labelCount - 1, 1))
                ctx.fillText(data[idx].time, idx * w / Math.max(data.length - 1, 1) - 18, h - 4)
            }
        }
        Connections {
            target: controller
            function onTrendChanged() { canvas.requestPaint() }
        }
    }
}
