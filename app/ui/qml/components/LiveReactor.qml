import QtQuick

ReactorVessel {
    id: root
    property var reactorData: ({})

    function refresh() {
        reactorData = controller.reactorByCode(reactorCode)
        if (reactorData && reactorData.code) {
            weightValue = reactorData.weight
            temperatureValue = reactorData.temperature
            feedTime = reactorData.feedTime
            status = reactorData.status
            mixing = reactorData.mixing
        }
    }
    Component.onCompleted: refresh()
    Connections {
        target: controller
        function onReactorsChanged() { root.refresh() }
    }
}
