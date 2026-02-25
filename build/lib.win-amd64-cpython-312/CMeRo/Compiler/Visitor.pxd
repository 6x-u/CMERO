cimport CMeRo

cdef class TreeVisitor:
    cdef public list access_path
    cdef dict dispatch_table

    cpdef visit(self, obj)
    cdef _visit(self, obj)
    cdef find_handler(self, obj)
    cdef _visitchild(self, child, parent, attrname, idx)
    cdef dict _visitchildren(self, parent, attrs, exclude)
    cpdef visitchildren(self, parent, attrs=*, exclude=*)
    cdef _raise_compiler_error(self, child, e)

cdef class VisitorTransform(TreeVisitor):
    cdef dict _process_children(self, parent, attrs=*, exclude=*)
    cpdef visitchildren(self, parent, attrs=*, exclude=*)
    cdef list _flatten_list(self, list orig_list)
    cpdef visitchild(self, parent, str attr, idx=*)

cdef class CMeRoTransform(VisitorTransform):
    cdef public context
    cdef public current_directives

cdef class ScopeTrackingTransform(CMeRoTransform):
    cdef public scope_type
    cdef public scope_node
    cdef visit_scope(self, node, scope_type)

cdef class EnvTransform(CMeRoTransform):
    cdef public list env_stack

cdef class MethodDispatcherTransform(EnvTransform):
    @CMeRo.final
    cdef _visit_binop_node(self, node)
    @CMeRo.final
    cdef _find_handler(self, match_name, bint has_kwargs)
    @CMeRo.final
    cdef _delegate_to_assigned_value(self, node, function, arg_list, kwargs)
    @CMeRo.final
    cdef _dispatch_to_handler(self, node, function, arg_list, kwargs)
    @CMeRo.final
    cdef _dispatch_to_method_handler(self, attr_name, self_arg,
                                     is_unbound_method, type_name,
                                     node, function, arg_list, kwargs)

cdef class RecursiveNodeReplacer(VisitorTransform):
    cdef public orig_node
    cdef public new_node

cdef class NodeFinder(TreeVisitor):
    cdef node
    cdef public bint found
