import QtQuick
import "../components"

Item {
    id: root
    property bool calibrationMode: false
    function reactorData(code) { return controller.reactorByCode(code) }
    function active(code) {
        var item = reactorData(code)
        return item && (item.status === "feeding" || item.status === "discharging")
    }
    Rectangle {
        anchors.fill: parent
        color: "#F4F7FC"
        gradient: Gradient {
            GradientStop { position: 0; color: "#EDF3FB" }
            GradientStop { position: 0.6; color: "#FAFBFE" }
            GradientStop { position: 1; color: "#EEF4FC" }
        }
    }

    MaterialTank {
        id: tank1
        z: 3
        x: parent.width * 0.13
        y: 45
        tankName: "原料罐1"
        materialName: "Al(OH)₃"
        liquidColor: "#7652C7"
        active: root.active("RC-5")
    }
    MaterialTank {
        id: tank2
        z: 3
        x: parent.width * 0.27
        y: 45
        tankName: "原料罐2"
        materialName: "H₂O"
        liquidColor: "#238CD2"
        active: root.active("RC-5")
    }
    MaterialTank {
        id: tank3
        z: 3
        x: parent.width * 0.61
        y: 45
        tankName: "原料罐3"
        materialName: "H₂SO₄"
        liquidColor: "#538354"
        active: root.active("RC-5-1") || root.active("RC-5-2")
    }

    Canvas {
        id: pipeLayer
        anchors.fill: parent
        z: 1
        antialiasing: true

        function line(ctx, points, color, width) {
            ctx.beginPath()
            ctx.moveTo(points[0].x, points[0].y)
            for (var i = 1; i < points.length; i++)
                ctx.lineTo(points[i].x, points[i].y)
            ctx.strokeStyle = color
            ctx.lineWidth = width
            ctx.lineCap = "round"
            ctx.lineJoin = "round"
            ctx.stroke()
        }

        function inlet(item, index) {
            var point = item.inletPoint(index)
            return item.mapToItem(root, point.x, point.y)
        }

        function tankOutlet(item) {
            return item.mapToItem(root, item.width / 2, item.height - 8)
        }

        onPaint: {
            var ctx = getContext("2d")
            ctx.clearRect(0, 0, width, height)
            var p1 = tankOutlet(tank1)
            var p2 = tankOutlet(tank2)
            var p3 = tankOutlet(tank3)
            var rc5a = inlet(rc5, 1)
            var rc5b = inlet(rc5, 3)
            var rc51a = inlet(rc51, 2)
            var rc52a = inlet(rc52, 4)

            line(ctx, [p1, Qt.point(p1.x, 250), Qt.point(rc5a.x, 250), rc5a],
                 "#7652C7", 3)
            line(ctx, [p2, Qt.point(p2.x, 280), Qt.point(rc5b.x, 280), rc5b],
                 "#238CD2", 3)
            line(ctx, [p3, Qt.point(p3.x, 315), Qt.point(rc51a.x, 315), rc51a],
                 "#538354", 3)
            line(ctx, [Qt.point(p3.x, 315), Qt.point(rc52a.x, 315), rc52a],
                 "#538354", 3)

            var rc5Out = rc5.mapToItem(root, 85, 256)
            var rc51Out = rc51.mapToItem(root, 85, 256)
            var rc52Out = rc52.mapToItem(root, 85, 256)
            line(ctx, [rc5Out, Qt.point(rc5Out.x, 700), Qt.point(rc51Out.x, 700)],
                 "#5F52C4", 3)
            line(ctx, [Qt.point(rc51Out.x, 700), Qt.point(rc52Out.x, 700)],
                 "#5F52C4", 3)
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

    LiveReactor {
        id: rc5
        z: 3
        x: parent.width * 0.16
        y: 385
        reactorCode: "RC-5"
        showTemperature: false
        calibrationMode: root.calibrationMode
        showCalibrationHandles: true
    }
    LiveReactor {
        id: rc51
        z: 3
        x: parent.width * 0.47
        y: 385
        reactorCode: "RC-5-1"
        showTemperature: false
        calibrationMode: root.calibrationMode
    }
    LiveReactor {
        id: rc52
        z: 3
        x: parent.width * 0.70
        y: 385
        reactorCode: "RC-5-2"
        showTemperature: false
        calibrationMode: root.calibrationMode
    }

    Rectangle {
        x: parent.width * 0.235
        y: 672
        width: parent.width * 0.25
        height: 4
        color: root.active("RC-5") ? "#5F52C4" : "#879ECC"
    }
    Rectangle {
        x: parent.width * 0.485
        y: 672
        width: 4
        height: 75
        color: root.active("RC-5") ? "#5F52C4" : "#879ECC"
    }
    Rectangle {
        x: parent.width * 0.53
        y: 704
        width: parent.width * 0.23
        height: 4
        color: root.active("RC-5-1") || root.active("RC-5-2") ? "#5F52C4" : "#879ECC"
    }
    Rectangle {
        x: parent.width * 0.645
        y: 704
        width: 4
        height: 42
        color: "#5F52C4"
    }
    Rectangle {
        x: parent.width * 0.585
        y: 746
        width: 190
        height: 48
        radius: 5
        color: "#F1F5FB"
        border.color: "#B7C9E6"
        Text {
            anchors.centerIn: parent
            text: "进行下一程序"
            color: "#1650B0"
            font.pixelSize: 19
            font.bold: true
        }
    }

    BottomStatusBar {
        x: 16
        y: parent.height - height - 14
        width: parent.width - 32
    }
}
