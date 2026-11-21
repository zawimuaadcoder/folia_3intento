// Dice si un dispositivo de audio (salida o micro) está en uso: busy / idle / absent
import CoreAudio
import Foundation

let target = (CommandLine.arguments.count > 1 ? CommandLine.arguments[1] : "CH720").lowercased()
let sys = AudioObjectID(kAudioObjectSystemObject)
var addr = AudioObjectPropertyAddress(mSelector: kAudioHardwarePropertyDevices,
                                      mScope: kAudioObjectPropertyScopeGlobal,
                                      mElement: kAudioObjectPropertyElementMain)
var size: UInt32 = 0
AudioObjectGetPropertyDataSize(sys, &addr, 0, nil, &size)
var ids = [AudioDeviceID](repeating: 0, count: Int(size) / MemoryLayout<AudioDeviceID>.size)
AudioObjectGetPropertyData(sys, &addr, 0, nil, &size, &ids)

var found = false, running = false
for id in ids {
    var nAddr = AudioObjectPropertyAddress(mSelector: kAudioObjectPropertyName,
                                           mScope: kAudioObjectPropertyScopeGlobal,
                                           mElement: kAudioObjectPropertyElementMain)
    var name: Unmanaged<CFString>?
    var s = UInt32(MemoryLayout<Unmanaged<CFString>?>.size)
    guard AudioObjectGetPropertyData(id, &nAddr, 0, nil, &s, &name) == noErr,
          let n = name?.takeRetainedValue() as String?,
          n.lowercased().contains(target) else { continue }
    found = true
    var rAddr = AudioObjectPropertyAddress(mSelector: kAudioDevicePropertyDeviceIsRunningSomewhere,
                                           mScope: kAudioObjectPropertyScopeGlobal,
                                           mElement: kAudioObjectPropertyElementMain)
    var r: UInt32 = 0
    var rs = UInt32(MemoryLayout<UInt32>.size)
    if AudioObjectGetPropertyData(id, &rAddr, 0, nil, &rs, &r) == noErr && r != 0 { running = true }
}
print(!found ? "absent" : (running ? "busy" : "idle"))
