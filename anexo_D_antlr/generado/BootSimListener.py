# Generated from C:\Users\victo\OneDrive\Desktop\PF_LFAC\PF_1IL143\anexo_D_antlr\BootSim.g4 by ANTLR 4.9.3
from antlr4 import *
if __name__ is not None and "." in __name__:
    from .BootSimParser import BootSimParser
else:
    from BootSimParser import BootSimParser

# This class defines a complete listener for a parse tree produced by BootSimParser.
class BootSimListener(ParseTreeListener):

    # Enter a parse tree produced by BootSimParser#programa.
    def enterPrograma(self, ctx:BootSimParser.ProgramaContext):
        pass

    # Exit a parse tree produced by BootSimParser#programa.
    def exitPrograma(self, ctx:BootSimParser.ProgramaContext):
        pass


    # Enter a parse tree produced by BootSimParser#SentenciaComando.
    def enterSentenciaComando(self, ctx:BootSimParser.SentenciaComandoContext):
        pass

    # Exit a parse tree produced by BootSimParser#SentenciaComando.
    def exitSentenciaComando(self, ctx:BootSimParser.SentenciaComandoContext):
        pass


    # Enter a parse tree produced by BootSimParser#SentenciaAsignar.
    def enterSentenciaAsignar(self, ctx:BootSimParser.SentenciaAsignarContext):
        pass

    # Exit a parse tree produced by BootSimParser#SentenciaAsignar.
    def exitSentenciaAsignar(self, ctx:BootSimParser.SentenciaAsignarContext):
        pass


    # Enter a parse tree produced by BootSimParser#SentenciaSi.
    def enterSentenciaSi(self, ctx:BootSimParser.SentenciaSiContext):
        pass

    # Exit a parse tree produced by BootSimParser#SentenciaSi.
    def exitSentenciaSi(self, ctx:BootSimParser.SentenciaSiContext):
        pass


    # Enter a parse tree produced by BootSimParser#SentenciaRepetir.
    def enterSentenciaRepetir(self, ctx:BootSimParser.SentenciaRepetirContext):
        pass

    # Exit a parse tree produced by BootSimParser#SentenciaRepetir.
    def exitSentenciaRepetir(self, ctx:BootSimParser.SentenciaRepetirContext):
        pass


    # Enter a parse tree produced by BootSimParser#SentenciaBloque.
    def enterSentenciaBloque(self, ctx:BootSimParser.SentenciaBloqueContext):
        pass

    # Exit a parse tree produced by BootSimParser#SentenciaBloque.
    def exitSentenciaBloque(self, ctx:BootSimParser.SentenciaBloqueContext):
        pass


    # Enter a parse tree produced by BootSimParser#CmdSimple.
    def enterCmdSimple(self, ctx:BootSimParser.CmdSimpleContext):
        pass

    # Exit a parse tree produced by BootSimParser#CmdSimple.
    def exitCmdSimple(self, ctx:BootSimParser.CmdSimpleContext):
        pass


    # Enter a parse tree produced by BootSimParser#CmdConNumero.
    def enterCmdConNumero(self, ctx:BootSimParser.CmdConNumeroContext):
        pass

    # Exit a parse tree produced by BootSimParser#CmdConNumero.
    def exitCmdConNumero(self, ctx:BootSimParser.CmdConNumeroContext):
        pass


    # Enter a parse tree produced by BootSimParser#CmdDisco.
    def enterCmdDisco(self, ctx:BootSimParser.CmdDiscoContext):
        pass

    # Exit a parse tree produced by BootSimParser#CmdDisco.
    def exitCmdDisco(self, ctx:BootSimParser.CmdDiscoContext):
        pass


    # Enter a parse tree produced by BootSimParser#CmdFirmware.
    def enterCmdFirmware(self, ctx:BootSimParser.CmdFirmwareContext):
        pass

    # Exit a parse tree produced by BootSimParser#CmdFirmware.
    def exitCmdFirmware(self, ctx:BootSimParser.CmdFirmwareContext):
        pass


    # Enter a parse tree produced by BootSimParser#CmdDispositivo.
    def enterCmdDispositivo(self, ctx:BootSimParser.CmdDispositivoContext):
        pass

    # Exit a parse tree produced by BootSimParser#CmdDispositivo.
    def exitCmdDispositivo(self, ctx:BootSimParser.CmdDispositivoContext):
        pass


    # Enter a parse tree produced by BootSimParser#CmdGestor.
    def enterCmdGestor(self, ctx:BootSimParser.CmdGestorContext):
        pass

    # Exit a parse tree produced by BootSimParser#CmdGestor.
    def exitCmdGestor(self, ctx:BootSimParser.CmdGestorContext):
        pass


    # Enter a parse tree produced by BootSimParser#CmdKernel.
    def enterCmdKernel(self, ctx:BootSimParser.CmdKernelContext):
        pass

    # Exit a parse tree produced by BootSimParser#CmdKernel.
    def exitCmdKernel(self, ctx:BootSimParser.CmdKernelContext):
        pass


    # Enter a parse tree produced by BootSimParser#esquema.
    def enterEsquema(self, ctx:BootSimParser.EsquemaContext):
        pass

    # Exit a parse tree produced by BootSimParser#esquema.
    def exitEsquema(self, ctx:BootSimParser.EsquemaContext):
        pass


    # Enter a parse tree produced by BootSimParser#firmware.
    def enterFirmware(self, ctx:BootSimParser.FirmwareContext):
        pass

    # Exit a parse tree produced by BootSimParser#firmware.
    def exitFirmware(self, ctx:BootSimParser.FirmwareContext):
        pass


    # Enter a parse tree produced by BootSimParser#dispositivo.
    def enterDispositivo(self, ctx:BootSimParser.DispositivoContext):
        pass

    # Exit a parse tree produced by BootSimParser#dispositivo.
    def exitDispositivo(self, ctx:BootSimParser.DispositivoContext):
        pass


    # Enter a parse tree produced by BootSimParser#expr.
    def enterExpr(self, ctx:BootSimParser.ExprContext):
        pass

    # Exit a parse tree produced by BootSimParser#expr.
    def exitExpr(self, ctx:BootSimParser.ExprContext):
        pass


    # Enter a parse tree produced by BootSimParser#ExprOrBin.
    def enterExprOrBin(self, ctx:BootSimParser.ExprOrBinContext):
        pass

    # Exit a parse tree produced by BootSimParser#ExprOrBin.
    def exitExprOrBin(self, ctx:BootSimParser.ExprOrBinContext):
        pass


    # Enter a parse tree produced by BootSimParser#ExprOrPaso.
    def enterExprOrPaso(self, ctx:BootSimParser.ExprOrPasoContext):
        pass

    # Exit a parse tree produced by BootSimParser#ExprOrPaso.
    def exitExprOrPaso(self, ctx:BootSimParser.ExprOrPasoContext):
        pass


    # Enter a parse tree produced by BootSimParser#ExprAndBin.
    def enterExprAndBin(self, ctx:BootSimParser.ExprAndBinContext):
        pass

    # Exit a parse tree produced by BootSimParser#ExprAndBin.
    def exitExprAndBin(self, ctx:BootSimParser.ExprAndBinContext):
        pass


    # Enter a parse tree produced by BootSimParser#ExprAndPaso.
    def enterExprAndPaso(self, ctx:BootSimParser.ExprAndPasoContext):
        pass

    # Exit a parse tree produced by BootSimParser#ExprAndPaso.
    def exitExprAndPaso(self, ctx:BootSimParser.ExprAndPasoContext):
        pass


    # Enter a parse tree produced by BootSimParser#ExprNotUn.
    def enterExprNotUn(self, ctx:BootSimParser.ExprNotUnContext):
        pass

    # Exit a parse tree produced by BootSimParser#ExprNotUn.
    def exitExprNotUn(self, ctx:BootSimParser.ExprNotUnContext):
        pass


    # Enter a parse tree produced by BootSimParser#ExprNotPaso.
    def enterExprNotPaso(self, ctx:BootSimParser.ExprNotPasoContext):
        pass

    # Exit a parse tree produced by BootSimParser#ExprNotPaso.
    def exitExprNotPaso(self, ctx:BootSimParser.ExprNotPasoContext):
        pass


    # Enter a parse tree produced by BootSimParser#ExprIgualPaso.
    def enterExprIgualPaso(self, ctx:BootSimParser.ExprIgualPasoContext):
        pass

    # Exit a parse tree produced by BootSimParser#ExprIgualPaso.
    def exitExprIgualPaso(self, ctx:BootSimParser.ExprIgualPasoContext):
        pass


    # Enter a parse tree produced by BootSimParser#ExprIgualBin.
    def enterExprIgualBin(self, ctx:BootSimParser.ExprIgualBinContext):
        pass

    # Exit a parse tree produced by BootSimParser#ExprIgualBin.
    def exitExprIgualBin(self, ctx:BootSimParser.ExprIgualBinContext):
        pass


    # Enter a parse tree produced by BootSimParser#ExprRelBin.
    def enterExprRelBin(self, ctx:BootSimParser.ExprRelBinContext):
        pass

    # Exit a parse tree produced by BootSimParser#ExprRelBin.
    def exitExprRelBin(self, ctx:BootSimParser.ExprRelBinContext):
        pass


    # Enter a parse tree produced by BootSimParser#ExprRelPaso.
    def enterExprRelPaso(self, ctx:BootSimParser.ExprRelPasoContext):
        pass

    # Exit a parse tree produced by BootSimParser#ExprRelPaso.
    def exitExprRelPaso(self, ctx:BootSimParser.ExprRelPasoContext):
        pass


    # Enter a parse tree produced by BootSimParser#ExprSumaBin.
    def enterExprSumaBin(self, ctx:BootSimParser.ExprSumaBinContext):
        pass

    # Exit a parse tree produced by BootSimParser#ExprSumaBin.
    def exitExprSumaBin(self, ctx:BootSimParser.ExprSumaBinContext):
        pass


    # Enter a parse tree produced by BootSimParser#ExprSumaPaso.
    def enterExprSumaPaso(self, ctx:BootSimParser.ExprSumaPasoContext):
        pass

    # Exit a parse tree produced by BootSimParser#ExprSumaPaso.
    def exitExprSumaPaso(self, ctx:BootSimParser.ExprSumaPasoContext):
        pass


    # Enter a parse tree produced by BootSimParser#ExprMultBin.
    def enterExprMultBin(self, ctx:BootSimParser.ExprMultBinContext):
        pass

    # Exit a parse tree produced by BootSimParser#ExprMultBin.
    def exitExprMultBin(self, ctx:BootSimParser.ExprMultBinContext):
        pass


    # Enter a parse tree produced by BootSimParser#ExprMultPaso.
    def enterExprMultPaso(self, ctx:BootSimParser.ExprMultPasoContext):
        pass

    # Exit a parse tree produced by BootSimParser#ExprMultPaso.
    def exitExprMultPaso(self, ctx:BootSimParser.ExprMultPasoContext):
        pass


    # Enter a parse tree produced by BootSimParser#ExprMenosUnario.
    def enterExprMenosUnario(self, ctx:BootSimParser.ExprMenosUnarioContext):
        pass

    # Exit a parse tree produced by BootSimParser#ExprMenosUnario.
    def exitExprMenosUnario(self, ctx:BootSimParser.ExprMenosUnarioContext):
        pass


    # Enter a parse tree produced by BootSimParser#ExprUnariaPaso.
    def enterExprUnariaPaso(self, ctx:BootSimParser.ExprUnariaPasoContext):
        pass

    # Exit a parse tree produced by BootSimParser#ExprUnariaPaso.
    def exitExprUnariaPaso(self, ctx:BootSimParser.ExprUnariaPasoContext):
        pass


    # Enter a parse tree produced by BootSimParser#ExprGrupo.
    def enterExprGrupo(self, ctx:BootSimParser.ExprGrupoContext):
        pass

    # Exit a parse tree produced by BootSimParser#ExprGrupo.
    def exitExprGrupo(self, ctx:BootSimParser.ExprGrupoContext):
        pass


    # Enter a parse tree produced by BootSimParser#ExprEntero.
    def enterExprEntero(self, ctx:BootSimParser.ExprEnteroContext):
        pass

    # Exit a parse tree produced by BootSimParser#ExprEntero.
    def exitExprEntero(self, ctx:BootSimParser.ExprEnteroContext):
        pass


    # Enter a parse tree produced by BootSimParser#ExprCadena.
    def enterExprCadena(self, ctx:BootSimParser.ExprCadenaContext):
        pass

    # Exit a parse tree produced by BootSimParser#ExprCadena.
    def exitExprCadena(self, ctx:BootSimParser.ExprCadenaContext):
        pass


    # Enter a parse tree produced by BootSimParser#ExprBooleano.
    def enterExprBooleano(self, ctx:BootSimParser.ExprBooleanoContext):
        pass

    # Exit a parse tree produced by BootSimParser#ExprBooleano.
    def exitExprBooleano(self, ctx:BootSimParser.ExprBooleanoContext):
        pass


    # Enter a parse tree produced by BootSimParser#ExprVariable.
    def enterExprVariable(self, ctx:BootSimParser.ExprVariableContext):
        pass

    # Exit a parse tree produced by BootSimParser#ExprVariable.
    def exitExprVariable(self, ctx:BootSimParser.ExprVariableContext):
        pass



del BootSimParser