{{/* Helper template to build names */}}
{{- define "isode-omega.name" -}}
{{- default .Chart.Name .Values.nameOverride -}}
{{- end -}}

{{- define "isode-omega.fullname" -}}
{{- printf "%s-%s" (default .Chart.Name .Values.nameOverride) .Release.Name -}}
{{- end -}}
