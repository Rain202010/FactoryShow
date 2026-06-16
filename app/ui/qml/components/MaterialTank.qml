import QtQuick

Item {
    id: root
    property string tankName: "原料罐"
    property string materialName: "--"
    property color liquidColor: "#76A9E7"
    property bool active: false
    width: 102
    height: 190

    Rectangle {
        x: 25
        y: 78
        width: 52
        height: 72
        radius: 5
        color: root.liquidColor
        opacity: 0.82
        gradient: Gradient {
            GradientStop { position: 0; color: Qt.lighter(root.liquidColor, 1.2) }
            GradientStop { position: 1; color: root.liquidColor }
        }
    }

    Image {
        anchors.fill: parent
        source: "../../assets/images/material_tank_body.png"
        fillMode: Image.Stretch
        smooth: true
        mipmap: true
    }

    Text {
        anchors.horizontalCenter: parent.horizontalCenter
        y: 37
        text: root.tankName
        color: "#194B9E"
        font.pixelSize: 11
        font.bold: true
    }
    Text {
        anchors.horizontalCenter: parent.horizontalCenter
        y: 55
        text: root.materialName
        color: "#17439B"
        font.pixelSize: 13
        font.bold: true
    }

    Rectangle {
        anchors.fill: parent
        anchors.margins: 4
        radius: 6
        color: "transparent"
        border.width: root.active ? 2 : 0
        border.color: "#276BE8"
        SequentialAnimation on opacity {
            running: root.active
            loops: Animation.Infinite
            NumberAnimation { from: 0.35; to: 1; duration: 600 }
            NumberAnimation { from: 1; to: 0.35; duration: 600 }
        }
    }
}
