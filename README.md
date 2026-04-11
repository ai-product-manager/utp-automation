# utp-automation

```mermaid
graph TD
    A([Inicio]) --> B{¿Tiene cuenta?}
    
    %% Camino de Registro
    B -- No --> C[Formulario de Registro]
    C --> D{¿Datos válidos?}
    D -- No --> E[Mostrar Error / Corregir]
    E --> C
    D -- Sí --> F[Guardar en Base de Datos]
    F --> G[Confirmación de Registro]
    G --> H[Redirigir a Login]
    
    %% Camino de Login
    B -- Sí --> H
    H[Ingresar Credenciales] --> I{Validar Credenciales}
    I -- Fallido --> J[¿Superó intentos?]
    J -- No --> K[Mostrar Error: Usuario/Password incorrectos]
    K --> H
    J -- Sí --> L[Bloquear Cuenta / Recuperar]
    
    I -- Exitoso --> M[Generar Token/Sesión]
    M --> N([Dashboard / Inicio de App])
