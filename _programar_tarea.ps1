$ErrorActionPreference = "Stop"

$carpeta = Split-Path -Parent $MyInvocation.MyCommand.Path
$bat     = Join-Path $carpeta "actualizar_auto.bat"
$nombre  = "Tablero Elyon - Actualizar y publicar"

Write-Host ""
Write-Host "=====================================================" -ForegroundColor Cyan
Write-Host " GRUPO ELYON - Actualizar cada 2 horas, de 11 a 17"     -ForegroundColor Cyan
Write-Host "=====================================================" -ForegroundColor Cyan
Write-Host ""

if (-not (Test-Path $bat)) {
    Write-Host "[ERROR] No se encuentra actualizar_auto.bat en la carpeta." -ForegroundColor Red
    Read-Host "Enter para salir"
    exit 1
}

try {
    # La tarea NO llama al .bat directamente: lo lanza _silencioso.vbs, que lo
    # corre sin ventana. Si se ejecuta el .bat derecho, cmd.exe abre su ventana
    # negra en primer plano cada dos horas, arriba de lo que uno este haciendo.
    # Si por politica de la PC no se pueden correr .vbs, se cae al metodo de
    # antes: mejor una ventana molesta que una tarea que no corre.
    $lanzador = Join-Path $carpeta "_silencioso.vbs"
    if (Test-Path $lanzador) {
        $accion = New-ScheduledTaskAction -Execute "wscript.exe" `
            -Argument ('//B //Nologo "{0}"' -f $lanzador) -WorkingDirectory $carpeta
        $modo = "sin ventana (via _silencioso.vbs)"
    } else {
        $accion = New-ScheduledTaskAction -Execute $bat -WorkingDirectory $carpeta
        $modo = "con ventana (falta _silencioso.vbs)"
    }

    # DIA DE SEMANA: una corrida por hora, de 10 a 18, que es la franja con
    # mercado abierto. Un trigger no admite varias horas, asi que se arma uno
    # por horario y se registran todos juntos: es una sola tarea con varios
    # disparadores, no varias tareas separadas.
    #
    # Eran cuatro corridas (11, 13, 15 y 17) mientras el .bat abria su ventana
    # negra en primer plano: cada corrida era una interrupcion y espaciarlas
    # tenia sentido. Con _silencioso.vbs eso dejo de pasar. Una corrida tarda
    # unos 4 minutos, muy por debajo del limite de 30, y el .bat solo publica
    # si algun dato cambio, asi que una por hora no genera ruido.
    #
    # Para cambiar la frecuencia alcanza con tocar este rango.
    $horarios = 10..18 | ForEach-Object { "{0:00}:00" -f $_ }

    # FIN DE SEMANA: una sola corrida, a las 11. Con los mercados cerrados no
    # hay dolar, MERVAL, caucion, acciones ni riesgo pais nuevos, y ningun
    # indice mensual sale un sabado. Si se mueven el dolar cripto (opera todos
    # los dias), la UVA (el BCRA la publica para todo el calendario) y el
    # monitor diario de Mudafy. Con una corrida alcanza, y ademas la fecha del
    # tablero deja de quedar clavada en el viernes hasta el lunes.
    $finde = "11:00"

    $trigger = @(
        foreach ($h in $horarios) {
            New-ScheduledTaskTrigger -Weekly `
                -DaysOfWeek Monday,Tuesday,Wednesday,Thursday,Friday `
                -At $h
        }
        New-ScheduledTaskTrigger -Weekly -DaysOfWeek Saturday,Sunday -At $finde
    )

    $settings = New-ScheduledTaskSettingsSet `
        -StartWhenAvailable `
        -AllowStartIfOnBatteries `
        -DontStopIfGoingOnBatteries `
        -ExecutionTimeLimit (New-TimeSpan -Minutes 30) `
        -MultipleInstances IgnoreNew

    Register-ScheduledTask -TaskName $nombre `
        -Action $accion -Trigger $trigger -Settings $settings `
        -Description "Actualiza las fuentes del Tablero Elyon (BCRA, UVA, CAC, MERVAL, caucion, dolar futuro, acciones, REM, riesgo pais e indices de la construccion, incluido el Indice Construya), regenera docs\index.html y lo publica en GitHub Pages. Corre lunes a viernes cada hora de 10 a 18, y sabados y domingos una vez a las 11." `
        -Force | Out-Null

    Write-Host "[OK] Tarea creada: '$nombre'" -ForegroundColor Green
    Write-Host ""
    Write-Host ("  Cuando  : lunes a viernes, cada hora de {0} a {1}" -f $horarios[0], $horarios[-1]) -ForegroundColor Gray
    Write-Host ("            sabados y domingos, una corrida a las {0}" -f $finde) -ForegroundColor Gray
    Write-Host ("  Como    : {0}" -f $modo) -ForegroundColor Gray
    Write-Host "  Si la PC estaba apagada, corre apenas la prendas." -ForegroundColor Gray
    Write-Host ("  Corridas por dia: {0} de lunes a viernes, 1 el fin de semana" -f $horarios.Count) -ForegroundColor Gray
    Write-Host "  Si se solapan dos corridas, la segunda se descarta." -ForegroundColor Gray
    Write-Host "  Solo publica en GitHub si algun dato cambio." -ForegroundColor Gray
    Write-Host "  Registro: log_actualizacion.txt (en esta carpeta)" -ForegroundColor Gray
    Write-Host ""

    $r = Read-Host "Probar la tarea ahora? (S/N)"
    if ($r -match '^[SsYy]') {
        Write-Host ""
        Write-Host "Ejecutando... puede tardar un minuto." -ForegroundColor Yellow
        Start-ScheduledTask -TaskName $nombre
        Start-Sleep -Seconds 45
        $info = Get-ScheduledTaskInfo -TaskName $nombre
        Write-Host ""
        Write-Host ("Ultimo resultado: {0}" -f $info.LastTaskResult) -ForegroundColor Gray
        Write-Host ("Proxima corrida : {0}" -f $info.NextRunTime)   -ForegroundColor Gray
        Write-Host ""
        $log = Join-Path $carpeta "log_actualizacion.txt"
        if (Test-Path $log) {
            Write-Host "--- ultimas lineas del registro ---" -ForegroundColor Cyan
            Get-Content $log -Tail 20
        }
    }
}
catch {
    Write-Host ""
    Write-Host "[ERROR] No se pudo crear la tarea:" -ForegroundColor Red
    Write-Host $_.Exception.Message -ForegroundColor Red
    Write-Host ""
    Write-Host "Proba cerrar y volver a abrir como Administrador." -ForegroundColor Yellow
}

Write-Host ""
Read-Host "Enter para salir"
