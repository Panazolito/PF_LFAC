grammar BootSim;

// ============================================================================
// Gramática equivalente de BootSim DSL en ANTLR 4 (Anexo D - Extensión Bono)
// Proyecto Final LFAC (1IL-143) - 2do Semestre 2026
// Traducción fiel de la gramática LALR(1) de codigo/parser.py a ANTLR 4 ALL(*)
// ============================================================================

programa
    : sentencia+ EOF
    ;

sentencia
    : comando PUNTOYCOMA                                             # SentenciaComando
    | SET ID ASIGNA expr PUNTOYCOMA                                  # SentenciaAsignar
    | IF expr THEN sentencia+ (ELSE sentencia+)? ENDIF               # SentenciaSi
    | REPEAT expr TIMES sentencia+ ENDREPEAT                         # SentenciaRepetir
    | BEGIN sentencia+ END                                           # SentenciaBloque
    ;

comando
    : (POWER_ON | RUN_POST | START_OS | SHOW_STATUS | RESET_SYSTEM)  # CmdSimple
    | (CHECK_CPU | CHECK_RAM) expr                                   # CmdConNumero
    | CHECK_DISK expr esquema                                        # CmdDisco
    | SET_FIRMWARE firmware                                          # CmdFirmware
    | SELECT_BOOT dispositivo                                        # CmdDispositivo
    | LOAD_BOOTLOADER GRUB                                           # CmdGestor
    | LOAD_KERNEL CADENA expr                                        # CmdKernel
    ;

esquema     : MBR | GPT ;
firmware    : BIOS | UEFI ;
dispositivo : DISK | USB | NETWORK ;

// Precedencia en ANTLR 4: se define implícitamente por el orden de alternativas
// (de mayor prioridad arriba a menor prioridad abajo).
// Nota sobre relacionales no asociativos: en PLY (<, >, <=, >=) son %nonassoc;
// aquí se separan en una regla dedicada exprRel para impedir a < b < c en sintaxis.
expr
    : exprOr
    ;

exprOr
    : exprOr OR exprAnd                                              # ExprOrBin
    | exprAnd                                                        # ExprOrPaso
    ;

exprAnd
    : exprAnd AND exprNot                                            # ExprAndBin
    | exprNot                                                        # ExprAndPaso
    ;

exprNot
    : NOT exprNot                                                    # ExprNotUn
    | exprIgual                                                      # ExprNotPaso
    ;

exprIgual
    : exprIgual (IGUAL | DISTINTO) exprRel                           # ExprIgualBin
    | exprRel                                                        # ExprIgualPaso
    ;

exprRel
    : exprSuma (MENOR | MAYOR | MENORIGUAL | MAYORIGUAL) exprSuma    # ExprRelBin
    | exprSuma                                                       # ExprRelPaso
    ;

exprSuma
    : exprSuma (MAS | MENOS) exprMult                                # ExprSumaBin
    | exprMult                                                       # ExprSumaPaso
    ;

exprMult
    : exprMult (MULT | DIV) exprUnaria                               # ExprMultBin
    | exprUnaria                                                     # ExprMultPaso
    ;

exprUnaria
    : MENOS exprUnaria                                               # ExprMenosUnario
    | exprPrimaria                                                   # ExprUnariaPaso
    ;

exprPrimaria
    : PARENIZQ expr PARENDER                                         # ExprGrupo
    | ENTERO                                                         # ExprEntero
    | CADENA                                                         # ExprCadena
    | (TRUE | FALSE)                                                 # ExprBooleano
    | ID                                                             # ExprVariable
    ;

// ============================================================================
// Reglas Léxicas (equivalentes a codigo/lexer.py)
// En ANTLR 4 las palabras reservadas deben declararse ANTES de la regla ID.
// ============================================================================

// Comandos (12)
POWER_ON        : 'POWER_ON' ;
CHECK_CPU       : 'CHECK_CPU' ;
CHECK_RAM       : 'CHECK_RAM' ;
CHECK_DISK      : 'CHECK_DISK' ;
SET_FIRMWARE    : 'SET_FIRMWARE' ;
RUN_POST        : 'RUN_POST' ;
SELECT_BOOT     : 'SELECT_BOOT' ;
LOAD_BOOTLOADER : 'LOAD_BOOTLOADER' ;
LOAD_KERNEL     : 'LOAD_KERNEL' ;
START_OS        : 'START_OS' ;
SHOW_STATUS     : 'SHOW_STATUS' ;
RESET_SYSTEM    : 'RESET_SYSTEM' ;

// Control de flujo y bloques (10)
SET       : 'SET' ;
IF        : 'IF' ;
THEN      : 'THEN' ;
ELSE      : 'ELSE' ;
ENDIF     : 'ENDIF' ;
REPEAT    : 'REPEAT' ;
TIMES     : 'TIMES' ;
ENDREPEAT : 'ENDREPEAT' ;
BEGIN     : 'BEGIN' ;
END       : 'END' ;

// Operadores y literales lógicos (5)
AND   : 'AND' ;
OR    : 'OR' ;
NOT   : 'NOT' ;
TRUE  : 'TRUE' ;
FALSE : 'FALSE' ;

// Opciones de hardware (8)
BIOS    : 'BIOS' ;
UEFI    : 'UEFI' ;
MBR     : 'MBR' ;
GPT     : 'GPT' ;
DISK    : 'DISK' ;
USB     : 'USB' ;
NETWORK : 'NETWORK' ;
GRUB    : 'GRUB' ;

// Operadores y delimitadores
IGUAL      : '==' ;
DISTINTO   : '!=' ;
MENORIGUAL : '<=' ;
MAYORIGUAL : '>=' ;
ASIGNA     : '=' ;
MENOR      : '<' ;
MAYOR      : '>' ;
MAS        : '+' ;
MENOS      : '-' ;
MULT       : '*' ;
DIV        : '/' ;
PARENIZQ   : '(' ;
PARENDER   : ')' ;
PUNTOYCOMA : ';' ;

// Literales e identificadores
CADENA : '"' (~["\r\n])* '"' ;
ENTERO : [0-9]+ ;
ID     : [A-Za-z_][A-Za-z_0-9]* ;

// Comentarios y espacios en blanco (ignorados)
COMENTARIO : ('#' | '//') ~[\r\n]* -> skip ;
WS         : [ \t\r\n]+ -> skip ;
