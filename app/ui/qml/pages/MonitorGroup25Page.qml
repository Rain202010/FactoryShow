import QtQuick
import QtQuick.Controls
import "../components"

Item {
    id: root
    property bool calibrationMode: false
    property var tankData: [
        ["原料罐1", "SO₄", "#8D7BD8", "SO4"],
        ["原料罐2", "H₂O", "#62A9EA", "H2O"],
        ["原料罐3", "2号液体①", "#9AC394", "LIQUID_2_1"],
        ["原料罐4", "2号液体②", "#E9B65E", "LIQUID_2_2"],
        ["原料罐5", "2号物剂", "#D9859F", "AGENT_2"],
        ["原料罐6", "SMS-9", "#70C7D9", "SMS_9"],
        ["原料罐7", "SMS-3", "#EA906A", "SMS_3"],
        ["原料罐8", "柠檬YG", "#A99CCF", "LEMON_YG"],
        ["原料罐9", "SMS1-200", "#AFC997", "SMS1_200"],
        ["原料罐10", "SMS2-200", "#84AFE0", "SMS2_200"]
    ]

    function materialActive(code) {
        var data = controller.reactors
        for (var i = 0; i < data.length; i++) {
            if (data[i].group === "GROUP_25" && data[i].materialCode === code &&
                    data[i].status === "feeding")
                return true
        }
        return false
    }
    function anyActive() {
        var data = controller.reactors
        for (var i = 0; i < data.length; i++)
            if (data[i].group === "GROUP_25" && data[i].status === "feeding") return true
        return false
    }

    Rectangle {
        anchors.fill: parent
        color: "#F5F8FD"
        gradient: Gradient {
            GradientStop { position: 0; color: "#EEF4FC" }
            GradientStop { position: 0.6; color: "#F9FBFE" }
            GradientStop { position: 1; color: "#EEF4FC" }
        }
    }

    Rectangle {
        x: parent.width * 0.235
        y: 31
        width: parent.width * 0.27
        height: 220
        radius: 10
        color: "transparent"
        border.color: "#3764B4"
        border.width: 2
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            y: -26
            text: "来源于上一程序"
            color: "#3159A3"
            font.pixelSize: 17
            font.bold: true
        }
    }

    Row {
        id: tanks
        z: 3
        x: 36
        y: 38
        width: parent.width - 72
        spacing: (width - 10 * 102) / 9
        Repeater {
            id: tankRepeater
            model: root.tankData
            MaterialTank {
                tankName: modelData[0]
                materialName: modelData[1]
                liquidColor: modelData[2]
                active: root.materialActive(modelData[3])
            }
        }
    }

    Canvas {
        id: pipeLayer
        anchors.fill: parent
        z: 1
        antialiasing: true

        function drawOrthogonal(ctx, startX, startY, endX, endY, color, width) {
            ctx.beginPath()
            ctx.moveTo(startX, startY)
            ctx.lineTo(endX, startY)
            ctx.lineTo(endX, endY)
            ctx.strokeStyle = color
            ctx.lineWidth = width
            ctx.stroke()
        }

        onPaint: {
            var ctx = getContext("2d")
            ctx.clearRect(0, 0, width, height)
            ctx.lineCap = "round"
            ctx.lineJoin = "round"

            var left = 24
            var right = width - 24
            var busTop = 238
            var busGap = 22

            for (var materialIndex = 0; materialIndex < root.tankData.length; materialIndex++) {
                var tankItem = tankRepeater.itemAt(materialIndex)
                if (!tankItem)
                    continue
                var tankPoint = tankItem.mapToItem(root, tankItem.width / 2, tankItem.height - 8)
                var busY = busTop + materialIndex * busGap
                ctx.beginPath()
                ctx.moveTo(left, busY)
                ctx.lineTo(right, busY)
                ctx.strokeStyle = root.tankData[materialIndex][2]
                ctx.lineWidth = 2
                ctx.globalAlpha = 0.7
                ctx.stroke()
                drawOrthogonal(ctx, tankPoint.x, tankPoint.y, tankPoint.x, busY,
                               root.tankData[materialIndex][2], 2)
            }

            ctx.globalAlpha = 0.9
            for (var reactorIndex = 0; reactorIndex < 5; reactorIndex++) {
                var reactorItem = reactorRepeater.itemAt(reactorIndex)
                if (!reactorItem)
                    continue
                for (var inletIndex = 0; inletIndex < 7; inletIndex++) {
                    var localPoint = reactorItem.inletPoint(inletIndex)
                    var inletPoint = reactorItem.mapToItem(root, localPoint.x, localPoint.y)
                    var sourceIndex = inletIndex
                    var sourceY = busTop + sourceIndex * busGap
                    drawOrthogonal(ctx, inletPoint.x, sourceY, inletPoint.x, inletPoint.y,
                                   root.tankData[sourceIndex][2], 2.2)
                }
            }
            ctx.globalAlpha = 1
        }

        Connections {
            target: controller
            function onLayoutChanged() { pipeLayer.requestPaint() }
            function onReactorsChanged() { pipeLayer.requestPaint() }
        }
        Component.onCompleted: requestPaint()
        onWidthChanged: requestPaint()
        onHeightChanged: requestPaint()
    }

    Row {
        id: reactors
        z: 3
        x: 35
        y: 480
        width: parent.width - 70
        spacing: (width - 5 * 242) / 4
        Repeater {
            id: reactorRepeater
            model: ["RC-25-1", "RC-25-2", "RC-25-3", "RC-25-4", "RC-25-5"]
            LiveReactor {
                reactorCode: modelData
                calibrationMode: root.calibrationMode
                showCalibrationHandles: index === 0
            }
        }
    }

    Rectangle {
        x: 120
        y: 780
        width: parent.width - 240
        height: 3
        color: root.anyActive() ? "#276BE8" : "#7EA1D9"
    }
    Rectangle {
        x: parent.width - 115
        y: 756
        width: 48
        height: 45
        radius: 20
        color: root.anyActive() ? "#2F78CC" : "#8BA4C1"
        border.width: 4
        border.color: "#43596F"
        RotationAnimation on rotation {
            running: root.anyActive()
            loops: Animation.Infinite
            from: 0
            to: 360
            duration: 900
        }
    }
    Text {
        x: parent.width - 56
        y: 766
        text: "泵"
        color: "#174BA3"
        font.pixelSize: 17
        font.bold: true
    }

    BottomStatusBar {
        x: 16
        y: parent.height - height - 14
        width: parent.width - 32
    }
}
