import QtQuick

Item {
    id: root
    property string reactorCode: "RC-25-1"
    property real weightValue: 0
    property real temperatureValue: 0
    property string feedTime: "00:00"
    property string status: "stable"
    property bool mixing: false
    property bool showTemperature: true
    property bool calibrationMode: false
    property bool showCalibrationHandles: false
    property var inletAnchors: controller.inletAnchors
    width: 242
    height: 310

    function inletPoint(index) {
        var anchor = inletAnchors[index]
        if (!anchor)
            return Qt.point(vesselFrame.x + vesselFrame.width / 2, vesselFrame.y)
        return Qt.point(vesselFrame.x + vesselFrame.width * anchor.x,
                        vesselFrame.y + vesselFrame.height * anchor.y)
    }

    Item {
        id: vesselFrame
        x: 0
        y: 10
        width: 170
        height: 246

        Rectangle {
            id: liquid
            x: 26
            y: 92
            width: 118
            height: 118
            radius: 8
            gradient: Gradient {
                GradientStop { position: 0; color: "#78D3FF" }
                GradientStop { position: 1; color: "#236DBB" }
            }
            opacity: status === "offline" ? 0.35 : 0.92
        }

        Image {
            id: mixer
            x: 57
            y: 49
            width: 58
            height: 166
            source: "../../assets/images/reactor_mixer.png"
            fillMode: Image.PreserveAspectFit
            opacity: root.status === "offline" ? 0.35 : 1
        }

        Rectangle {
            visible: root.mixing
            anchors.horizontalCenter: parent.horizontalCenter
            y: 108
            width: 116
            height: 45
            radius: 50
            color: "transparent"
            border.width: 2
            border.color: "#B8ECFF"
            opacity: 0.8
            SequentialAnimation on rotation {
                running: root.mixing
                loops: Animation.Infinite
                NumberAnimation { from: 0; to: 360; duration: 1100 }
            }
        }
        Image {
            anchors.fill: parent
            source: "../../assets/images/reactor_body.png"
            fillMode: Image.Stretch
            opacity: root.status === "offline" ? 0.55 : 1
            smooth: true
            mipmap: true
        }

        Repeater {
            model: 7
            Rectangle {
                required property int index
                property var anchorData: root.inletAnchors[index]
                width: 24
                height: 24
                radius: 12
                x: vesselFrame.width * anchorData.x - width / 2
                y: vesselFrame.height * anchorData.y - height / 2
                visible: root.calibrationMode && root.showCalibrationHandles
                color: "#F04444"
                border.width: 2
                border.color: "white"
                z: 20

                Text {
                    anchors.centerIn: parent
                    text: index + 1
                    color: "white"
                    font.pixelSize: 12
                    font.bold: true
                }

                MouseArea {
                    anchors.fill: parent
                    preventStealing: true
                    onPositionChanged: function(mouse) {
                        if (!pressed)
                            return
                        var point = mapToItem(vesselFrame, mouse.x, mouse.y)
                        controller.updateInletAnchor(
                            index,
                            Math.max(0, Math.min(1, point.x / vesselFrame.width)),
                            Math.max(0, Math.min(1, point.y / vesselFrame.height))
                        )
                    }
                    onReleased: controller.saveDiagramLayout()
                }
            }
        }
    }

    Rectangle {
        x: 32
        y: 263
        width: 107
        height: 31
        radius: 4
        color: "#1D4B91"
        Text {
            anchors.centerIn: parent
            text: root.reactorCode
            color: "white"
            font.pixelSize: 17
            font.bold: true
        }
    }

    Column {
        x: 176
        y: 76
        width: 66
        spacing: 8
        Text { text: "温度"; visible: root.showTemperature; color: "#2556A5"; font.bold: true }
        Text {
            visible: root.showTemperature
            text: root.status === "offline" ? "离线" : root.temperatureValue.toFixed(1) + " °C"
            color: "#174AA4"; font.pixelSize: 15; font.bold: true
        }
        Text { text: "重量"; color: "#2556A5"; font.bold: true }
        Text {
            text: root.status === "offline" ? "离线" : root.weightValue.toFixed(1) + " kg"
            color: "#174AA4"; font.pixelSize: 15; font.bold: true
        }
        Text { text: "加料时间"; color: "#2556A5"; font.bold: true }
        Text { text: root.feedTime; color: "#174AA4"; font.pixelSize: 15; font.bold: true }
    }
}
