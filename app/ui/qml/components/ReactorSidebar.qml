import QtQuick
import QtQuick.Controls

Rectangle {
    id: root
    property string selectedCode: "RC-25-1"
    signal selected(string code)
    width: 204
    radius: 6
    color: "#FAFCFF"
    border.color: "#DCE7F6"

    Text {
        x: 24
        y: 25
        text: "反应釜选择"
        color: "#1749A2"
        font.pixelSize: 18
        font.bold: true
    }
    Column {
        x: 22
        y: 75
        width: parent.width - 44
        spacing: 21
        Repeater {
            model: controller.reactorDefinitions
            Row {
                spacing: 14
                Rectangle {
                    width: 20
                    height: 20
                    radius: 10
                    border.width: 1
                    border.color: "#4A82E6"
                    color: root.selectedCode === modelData.code ? "#1474EC" : "white"
                    Text {
                        anchors.centerIn: parent
                        text: root.selectedCode === modelData.code ? "✓" : ""
                        color: "white"
                        font.pixelSize: 12
                    }
                    MouseArea {
                        anchors.fill: parent
                        onClicked: {
                            root.selectedCode = modelData.code
                            root.selected(modelData.code)
                        }
                    }
                }
                Text {
                    text: modelData.code
                    color: "#1749A2"
                    font.pixelSize: 16
                    MouseArea {
                        anchors.fill: parent
                        onClicked: {
                            root.selectedCode = modelData.code
                            root.selected(modelData.code)
                        }
                    }
                }
            }
        }
    }
}
