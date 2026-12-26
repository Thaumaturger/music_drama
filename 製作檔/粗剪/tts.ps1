param($list,$out,$voice='Zhiwei',$rate=1.0)
[void][Windows.Media.SpeechSynthesis.SpeechSynthesizer,Windows.Media.SpeechSynthesis,ContentType=WindowsRuntime]; [void][Windows.Storage.Streams.DataReader,Windows.Storage.Streams,ContentType=WindowsRuntime]; Add-Type -AssemblyName System.Runtime.WindowsRuntime
$m=([System.WindowsRuntimeSystemExtensions].GetMethods() | Where-Object { $_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1' })[0]
function Wait-Op($op,$t){ $k=$m.MakeGenericMethod($t).Invoke($null,@($op)); $k.Wait(); $k.Result }
$s=New-Object Windows.Media.SpeechSynthesis.SpeechSynthesizer; $s.Voice=[Windows.Media.SpeechSynthesis.SpeechSynthesizer]::AllVoices | Where-Object { $_.DisplayName -like "*$voice*" } | Select-Object -First 1; $s.Options.SpeakingRate=$rate
foreach($l in [IO.File]::ReadAllLines($list,[Text.Encoding]::UTF8)){ $id,$t=$l -split "`t",2; $st=Wait-Op ($s.SynthesizeTextToStreamAsync($t)) ([Windows.Media.SpeechSynthesis.SpeechSynthesisStream]); $r=New-Object Windows.Storage.Streams.DataReader($st.GetInputStreamAt(0)); [void](Wait-Op ($r.LoadAsync([uint32]$st.Size)) ([uint32])); $b=New-Object byte[] $st.Size; $r.ReadBytes($b); [IO.File]::WriteAllBytes("$out\$id.wav",$b) }
"$($s.Voice.DisplayName) done"
